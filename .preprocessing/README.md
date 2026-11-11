This folder contains pre-processing scripts that handle the raw data (e.g. raw observation data).

- `make_mesh_ready.ipynb`: gives the raw coarse meshes in `raw_meshes/` a bathymetry derived from the original mesh, fitted so that each coarse element has the same area-mean depth as the original. Writes `Mesh300.mesh`, `Mesh500.mesh`, `Mesh1100.mesh` and `Mesh3000.mesh` to `input/` and makes diagnostic plots of the fit.
- `create_mesh.ipynb`: previous version that created the old meshes (Mesh200, Mesh900, Mesh3500). Superseded by `make_mesh_ready.ipynb`.
- `make_samples.ipynb`: creates the reduced output files in `output_sample/`.
- `convert_observations_to_dfs0.py`: converts the observation CSV files in `observations_csv/` to one `.dfs0` per station in `observations/`, and checks the result against `observations/stations.csv`.
