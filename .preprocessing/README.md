This folder contains pre-processing scripts and the raw data they use.

- `make_mesh_ready.ipynb`: gives the raw coarse meshes in `raw_meshes/` a bathymetry derived from the original mesh, fitted so that each coarse element has the same area-mean depth as the original. Writes `Mesh300.mesh`, `Mesh500.mesh`, `Mesh1100.mesh` and `Mesh3000.mesh` to this folder (they are then moved to `input/`) and makes diagnostic plots of the fit. It also saves the node coordinates of the original mesh to `original_bathy.xyz`.
- `raw_meshes/`: the four coarse meshes (`SNS_Mesh_<elements>_elems.mesh`, with 286, 506, 1105 and 3074 elements) before the bathymetry is added.
- `original_bathy.xyz`: node coordinates (longitude, latitude, z) of the original mesh (`input/Mesh_8000_elems_HD_v2.mesh`), written by `make_mesh_ready.ipynb`.
- `convert_observations_to_dfs0.py`: converts the observation CSV files in `observations_csv/` to one `.dfs0` per station in `observations/`, and checks the result against `observations/stations.csv`.
- `observations_csv/`: observation CSV files, `<station_id>_wl.csv` for water level and `<station_id>_u_v.csv` for current velocity (`MO_NN_u_v.csv`, not used in this case).
- `add_obs_to_coarse_meshes.ipynb`: adds stations that are missing from the point output of the coarse models (`output/Points_<mesh>.dfs0`), using the area output (`output/Area_<mesh>.dfsu`): Dover for Mesh500 and Mesh300 (outside these meshes, nearest element) and Lowestoft for all four meshes (interpolated to the station location).
- `make_samples.ipynb`: creates the reduced output files in `output_sample/`.
