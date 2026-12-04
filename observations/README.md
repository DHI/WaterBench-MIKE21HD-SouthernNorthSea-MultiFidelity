# Observations

Observation data for validation of the model.

- One `.dfs0` file per station, named `<station_id>.dfs0`. Each variable observed at a station is an item in its file, tagged with its EUM item type and unit:
  - Water level stations: items `water_level_filtered` and `water_level_raw` (Surface Elevation, m). The series are mean-subtracted, i.e. relative to a zero mean rather than an absolute vertical datum.
- `stations.csv` is the station manifest, with one row per station: `station_id` (matches the `.dfs0` file name), `lon`, `lat`, `crs` (`EPSG:4326`) and `vertical_datum`.

