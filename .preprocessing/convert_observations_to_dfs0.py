"""Convert the observation CSV files to one .dfs0 per station.

Input : .preprocessing/observations_csv/<station_id>_wl.csv   (water level)
        .preprocessing/observations_csv/<station_id>_u_v.csv  (current velocity)
Output: observations/<station_id>.dfs0

Each output file holds every variable observed at that station as a separate
item tagged with its EUM item type and unit (WaterBench STRUCTURE.md, section 8):

- water level -> items 'water_level_filtered', 'water_level_raw'
                 (EUM Surface Elevation [m]; the series are mean-subtracted,
                 so the type matches the model output item 'Surface elevation')
- currents    -> items 'u', 'v' (EUM u/v velocity component [m/s])

Values are written as float64, so the conversion is lossless. Missing values
(NaN) are stored as delete values. After writing, the script re-reads each file
and checks it against the source CSV and the station manifest
observations/stations.csv.

Run from the repository root or from .preprocessing/:

    python .preprocessing/convert_observations_to_dfs0.py
"""

from __future__ import annotations

from pathlib import Path

import mikeio
import numpy as np
import pandas as pd
from mikeio import EUMType, EUMUnit, ItemInfo

REPO = Path(__file__).resolve().parent.parent
CSV_DIR = REPO / ".preprocessing" / "observations_csv"
OBS_DIR = REPO / "observations"
MANIFEST = OBS_DIR / "stations.csv"

# filename suffix -> {csv column: (EUM type, EUM unit)}
VARIABLES = {
    "_wl": {
        "water_level_filtered": (EUMType.Surface_Elevation, EUMUnit.meter),
        "water_level_raw": (EUMType.Surface_Elevation, EUMUnit.meter),
    },
    "_u_v": {
        "u": (EUMType.u_velocity_component, EUMUnit.meter_per_sec),
        "v": (EUMType.v_velocity_component, EUMUnit.meter_per_sec),
    },
}


def split_name(csv_path: Path) -> tuple[str, str]:
    """'Cromer_wl.csv' -> ('Cromer', '_wl'); 'MO_NN_u_v.csv' -> ('MO_NN', '_u_v')."""
    stem = csv_path.stem
    for suffix in VARIABLES:
        if stem.endswith(suffix):
            return stem[: -len(suffix)], suffix
    raise ValueError(f"Unrecognised observation file name: {csv_path.name}")


def read_csv(csv_path: Path, columns: list[str]) -> pd.DataFrame:
    df = pd.read_csv(csv_path, index_col=0)
    df.index = pd.to_datetime(df.index, format="ISO8601")
    missing = set(columns) - set(df.columns)
    if missing:
        raise ValueError(f"{csv_path.name}: missing columns {sorted(missing)}")
    if not df.index.is_monotonic_increasing or df.index.has_duplicates:
        raise ValueError(f"{csv_path.name}: time index not strictly increasing")
    return df[columns].astype("float64")


def collect_sources() -> dict[str, list[tuple[Path, str]]]:
    """station_id -> list of (csv file, variable suffix)."""
    sources: dict[str, list[tuple[Path, str]]] = {}
    for csv_path in sorted(CSV_DIR.glob("*.csv")):
        sid, suffix = split_name(csv_path)
        sources.setdefault(sid, []).append((csv_path, suffix))
    if not sources:
        raise FileNotFoundError(f"No observation CSV files found in {CSV_DIR}")
    return sources


def build_frame(files: list[tuple[Path, str]]) -> tuple[pd.DataFrame, list[ItemInfo]]:
    """Combine all variables of one station on a common (outer-joined) time axis."""
    frames, items = [], []
    for csv_path, suffix in files:
        spec = VARIABLES[suffix]
        frames.append(read_csv(csv_path, list(spec)))
        items += [ItemInfo(col, etype, eunit) for col, (etype, eunit) in spec.items()]
    df = pd.concat(frames, axis=1, join="outer").sort_index()
    if df.columns.has_duplicates:
        raise ValueError(f"Duplicate variables for one station: {list(df.columns)}")
    return df, items


def write_dfs0(df: pd.DataFrame, items: list[ItemInfo], fn: Path) -> None:
    ds = mikeio.Dataset(
        [
            mikeio.DataArray(df[item.name].to_numpy(), time=df.index, item=item)
            for item in items
        ]
    )
    ds.to_dfs(fn, dtype=np.float64)


def verify(df: pd.DataFrame, items: list[ItemInfo], fn: Path) -> None:
    ds = mikeio.read(fn)
    assert ds.n_timesteps == len(df), f"{fn.name}: time step count differs"
    assert (ds.time == df.index).all(), f"{fn.name}: time axis differs"
    for item in items:
        got = ds[item.name]
        assert got.type == item.type, f"{fn.name}/{item.name}: EUM type {got.type}"
        assert got.unit == item.unit, f"{fn.name}/{item.name}: EUM unit {got.unit}"
        assert np.allclose(
            got.to_numpy(), df[item.name].to_numpy(), equal_nan=True, rtol=0, atol=0
        ), f"{fn.name}/{item.name}: values differ from CSV"


def check_manifest(station_ids: set[str]) -> None:
    """Bidirectional referential integrity: manifest rows <-> .dfs0 files."""
    manifest_ids = set(pd.read_csv(MANIFEST)["station_id"].astype(str))
    dfs0_ids = {p.stem for p in OBS_DIR.glob("*.dfs0")}
    problems = []
    if manifest_ids - dfs0_ids:
        problems.append(f"manifest rows without .dfs0: {sorted(manifest_ids - dfs0_ids)}")
    if dfs0_ids - manifest_ids:
        problems.append(f".dfs0 files without manifest row: {sorted(dfs0_ids - manifest_ids)}")
    if station_ids - manifest_ids:
        problems.append(f"converted stations not in manifest: {sorted(station_ids - manifest_ids)}")
    if problems:
        raise ValueError("stations.csv is out of sync: " + "; ".join(problems))


def main() -> None:
    sources = collect_sources()
    for sid, files in sources.items():
        df, items = build_frame(files)
        fn = OBS_DIR / f"{sid}.dfs0"
        write_dfs0(df, items, fn)
        verify(df, items, fn)
        names = ", ".join(i.name for i in items)
        print(f"{fn.relative_to(REPO)}: {len(df)} time steps "
              f"({df.index[0]} - {df.index[-1]}), items [{names}]")
    check_manifest(set(sources))
    print(f"OK: {len(sources)} station files written and verified; stations.csv in sync.")


if __name__ == "__main__":
    main()
