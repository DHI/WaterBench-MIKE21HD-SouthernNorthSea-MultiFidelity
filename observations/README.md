This folder contains observation data that can be used for the validation of the model. There is more data available in the parent WaterBench.

- One `.dfs0` file per station, named `<station_id>.dfs0`. Each variable observed at a station is an item in its file, tagged with its EUM item type and unit:
  - Water level stations: items `water_level_filtered` and `water_level_raw` (Surface Elevation, m). The series are mean-subtracted, i.e. relative to a zero mean rather than an absolute vertical datum.
  - `MO_NN` (currents): items `u` and `v` (u/v velocity component, m/s).
- `stations.csv` is the station manifest, with one row per station: `station_id` (matches the `.dfs0` file name), `lon`, `lat`, `crs` (`EPSG:4326`) and `vertical_datum`.

The `.dfs0` files are produced from the CSV files in `.preprocessing/observations_csv/` by `.preprocessing/convert_observations_to_dfs0.py`.
