This folder contains pre-processing scripts that handle the raw data (e.g. raw observation data).

- `create_mesh.ipynb`: creates the coarse meshes and interpolates the bathymetry (`original_bathy.xyz`) onto them.
- `make_samples.ipynb`: creates the reduced output files in `output_sample/`.
- `convert_observations_to_dfs0.py`: converts the observation CSV files in `observations_csv/` to one `.dfs0` per station in `observations/`, and checks the result against `observations/stations.csv`.
