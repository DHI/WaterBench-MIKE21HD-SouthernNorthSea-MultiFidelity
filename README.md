[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24322194-blue)](https://doi.org/10.5281/zenodo.24322194)

# Hydrodynamic model of the Southern North Sea: Multi-Fidelity Extension

This repository is a multi-fidelity extension of the [Southern North Sea MIKE 21
model](https://github.com/DHI/WaterBench-MIKE21HD-SouthernNorthSea). It provides
four coarser-resolution meshes for multi-fidelity studies. For background on
the model domain, input data, observations, and modelling approach, see the
[parent repository](https://github.com/DHI/WaterBench-MIKE21HD-SouthernNorthSea).

The multi-fidelity case is cited as:

> DHI. (2026). *Multi-fidelity Hydrodynamic model of the Southern North Sea: MIKE21 model
> setup, outputs and observation data* (1.0) [Data set]. Zenodo.
> https://doi.org/10.5281/zenodo.24322194

## Case description

The case uses the MIKE 21 Flow Model FM, a two-dimensional depth-averaged
hydrodynamic model of the Southern North Sea. The domain covers the southern
North Sea and adjacent coasts. The model is driven by water-level and current
boundary conditions, wind, and air pressure. Outputs include surface elevation
and the two horizontal current-velocity components.

The four coarse meshes in this repository have coarser resolutions than the
highest fidelity parent model and are intended for comparative and multi-fidelity
research. See the parent repository for further technical details and context.

This benchmark is intended for education and research, not operational
forecasting or safety-critical decisions.

> ⚠️ **Important Disclaimer**  
> This model setup is a **highly simplified version** of a hindcast model developed by DHI. The mesh has been reduced from over **150,000** to approximately **8,000 elements**, and in the current dataset even coarser meshes. Input data is coarser in both time and space. As a result, model accuracy is lower.
>  
> This model is **not calibrated** for operational use. It is intended for **educational and research purposes only**, and the results **must not** be used for decision-making. The performance shown here does **not** reflect that of DHI’s high-resolution models.


### Meshes

The original data has a mesh of 8566 elements. The four coarser models have 3074, 1105, 506 and 286 elements, respectively. Each model is generating 2 years of data with output resolution of 30 minutes, equaling 34943 time steps. In all runs, the same solver settings are used. Each model was run twice with MIKE FM HD version 25.0.3 (2027): once with the GPU engine and once with the CPU engine. The computation times are the total elapsed (wall-clock) times reported in the model log files, found in [model/](model/) for the GPU runs and [model/cpu_logs/](model/cpu_logs/) for the CPU runs.

| Mesh name (elements) | Mesh element size (km) | Output data size (GB) | GPU comp. time (s) | GPU hardware | CPU comp. time (s) | CPU hardware |
|---|---|---|---|---|---|---|
| Original (8566) | 8.0 (1.9–12.7) | 3.61 | 1064 | NVIDIA L4 GPU, 1 subdomain × 2 threads | 10600 | AMD EPYC 7B13 (4 vCPUs, 15 GB RAM), 4 subdomains × 1 thread |
| Mesh3000 (3074) | 13.3 (5.1–26.5) | 1.30 | 580 | NVIDIA L4 GPU, 1 subdomain × 2 threads | 1848 | AMD EPYC 7B13 (4 vCPUs, 15 GB RAM), 2 subdomains × 1 thread |
| Mesh1100 (1105) | 22.2 (9.6–37.1) | 0.47 | 575 | NVIDIA L4 GPU, 1 subdomain × 2 threads | 777 | AMD EPYC 7B13 (4 vCPUs, 15 GB RAM), 1 subdomain × 2 threads |
| Mesh500 (506) | 32.9 (22.8–49.9) | 0.22 | 567 | NVIDIA L4 GPU, 1 subdomain × 2 threads | 415 | AMD EPYC 7B13 (4 vCPUs, 15 GB RAM), 1 subdomain × 1 thread |
| Mesh300 (286) | 43.7 (25.9–57.5) | 0.13 | 559 | NVIDIA L4 GPU, 1 subdomain × 2 threads | 251 | AMD EPYC 7B13 (4 vCPUs, 15 GB RAM), 1 subdomain × 1 thread |

The figure below shows the different meshes, and the next figure shows a comparison of the model results from these meshes.

![Comparison of the five meshes: Mesh300, Mesh500, Mesh1100, Mesh3000 and the original mesh](figures/meshes_comparison.png)

![Comparison of model results on the five meshes](figures/surface_elevation_comparison.png)


## Data overview
Some data from the parent repository is available here, while the large files are only available in the parent repository. Most multi-fidelity files are available in github as well as Zenodo, while the large files are only available in Zenodo. See the overview below.

<table>
  <thead>
    <tr><th>Category</th><th>Specifics</th><th>Location</th></tr>
  </thead>
  <tbody>
    <tr><td rowspan="2">Meshes</td><td>Low fidelity</td><td>Github repository (<a href="input/">input/</a>)</td></tr>
    <tr><td>High fidelity</td><td>Github repository (<a href="input/">input/</a>)</td></tr>
    <tr><td rowspan="2">Model setups and logs</td><td>Low fidelity</td><td>Github repository (<a href="model/">model/</a>)</td></tr>
    <tr><td>High fidelity</td><td>Github repository (<a href="model/">model/</a>)</td></tr>
    <tr><td rowspan="2">Input</td><td>Boundary conditions</td><td>Github repository (<a href="input/">input/</a>)</td></tr>
    <tr><td>Meteorological forcing</td><td><a href="https://doi.org/10.5281/zenodo.24684155">Zenodo – parent dataset</a></td></tr>
    <tr><td rowspan="2">Output data</td><td>Low fidelity</td><td><a href="https://doi.org/10.5281/zenodo.24322194">Zenodo – multi-fidelity dataset</a></td></tr>
    <tr><td>High fidelity</td><td><a href="https://doi.org/10.5281/zenodo.24684155">Zenodo – parent dataset</a></td></tr>
  </tbody>
</table>

## High-fidelity output

High-fidelity output data from the parent model is not included in this
repository. Download it from the parent dataset on
[Zenodo](https://doi.org/10.5281/zenodo.24684155).

The parent dataset can be cited as:

> DHI. (2026). Hydrodynamic model of the Southern North Sea: 
> MIKE21 model setup, outputs and observation data (Version v2) [Dataset]. Zenodo.
> https://doi.org/10.5281/zenodo.24684155

See the [LICENSE](LICENSE) file for usage conditions.

## Low-fidelity models
The low-fidelity models use the same input data (boundary conditions and meteorological forcings) 
as the high-fidelity model. 

The bathymetry of the coarse meshes is derived from the original mesh. The node depths are fitted so
that each coarse element has the same mean depth over its area as the original bathymetry, which keeps
the water volume of each coarse mesh within 0.2% of the original. No depth cutoff is applied. See
[`.preprocessing/make_mesh_ready.ipynb`](.preprocessing/make_mesh_ready.ipynb) for the method and
diagnostic plots.


# Getting started

To get started with this multi-fidelity test case, follow these steps:

1. Download repository from Zenodo (`MIKE21HD-SouthernNorthSea-MultiFidelity-repo.zip`) OR clone [https://github.com/DHI/WaterBench-MIKE21HD-SouthernNorthSea-MultiFidelity](https://github.com/DHI/WaterBench-MIKE21HD-SouthernNorthSea-MultiFidelity).
2. Download multi-fidelity output data from Zenodo (`MIKE21HD-SouthernNorthSea-MultiFidelity-output.zip`) and place it in the `/output` folder.
3. Download high-fidelity output data (`MIKE21HD-SouthernNorthSea-output.zip`) from parent Zenodo publication [https://doi.org/10.5281/zenodo.24684155](https://doi.org/10.5281/zenodo.24684155) and place it in the `/output` folder.
4. Download wind-forcing data ( `MIKE21HD-SouthernNorthSea-input.zip`) from parent Zenodo publication [https://doi.org/10.5281/zenodo.24684155](https://doi.org/10.5281/zenodo.24684155) and place it in the `/input` folder. 

# Data sources

The model-related data sources are:

| Data   | Source|  Citation | License | 
| -------- | ------- | ------- | ------- |
| Mesh | The mesh is developed by DHI. | Repository citation, see the top | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| Bathymetry | The bathymetry is based on: <br> 1: the EMODnet Bathymetry Digital Terrain Model (DTM) 2020. <br> 2: Rijkswaterstaat’s bathymetric measurements along the Dutch coasts <br> 3: FUGRO’s bathymetric measurements at the HKZ, HKN and HKW wind farm zones <br> 4: MMT SWEDEN AB’s bathymetric survey for the TNW wind farm zone <br> 5: GEOxyz’s bathymetric survey of IJmuiden Ver wind farm zone (alpha and beta) <br> 6: FUGRO’s bathymetric survey of IJmuiden Ver Wind Farm Zone (gamma). <br>The bathymetry data is interpolated onto the mesh. | 1: EMODnet Bathymetry Consortium (2020). EMODnet Digital Bathymetry (DTM 2020).EMODnet Bathymetry Consortium [https://doi.org/10.12770/bb6a87dd-e579-4036-abe1-e649cea9881a](https://doi.org/10.12770/bb6a87dd-e579-4036-abe1-e649cea9881a) <br>For the rest, more information can be found in: DHI, "Metocean Assessment Modelling Report, IJmuiden Ver Wind Farm Zone", Dec 2023, URL: [https://offshorewind.rvo.nl/file/download/bfa49f34-f894-4562-882f-eb1a8b7497e9/ijv_20231222-dhi-metocean-modelling.pdf](https://offshorewind.rvo.nl/file/download/bfa49f34-f894-4562-882f-eb1a8b7497e9/ijv_20231222-dhi-metocean-modelling.pdf) (accessed: 2024-11-13) | The data has been interpolated to the mesh resolution such that the original resolution is no longer represented nor reproduceable from the attached mesh. Hence, the mesh with the depth estimates is shared under the same licence as the rest of this repository, namely [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). |
| Wind and Air pressure | A subsampled version of the high-resolution ERA5+Weather Research & Forecasting model (WRF) data used for the [RVO project](https://offshorewind.rvo.nl/file/download/bfa49f34-f894-4562-882f-eb1a8b7497e9/ijv_20231222-dhi-metocean-modelling.pdf). The data is subsampled in space to 16km and temporally to hourly data.  | Repository citation, see the top. | Only non-commercial use: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). |
| Boundary condition | A subsampled version of the high-resolution data from a regional model used for the [RVO project](https://offshorewind.rvo.nl/file/download/bfa49f34-f894-4562-882f-eb1a8b7497e9/ijv_20231222-dhi-metocean-modelling.pdf). The data is subsampled to 16 spatial points on the North boundary and 9 points in the South.  | Original citation: DHI, "DHI North Europe Hydrodynamic Model forced with ERA5 Validation Report," 2023. For citing the subsampled data, cite this repository, see the top.  | Only non-commercial use: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). |


For validation, in-situ data from different sources is used. The following changes have been made to the data:

- **Water level observations**: Only data points marked as "good" according to quality flags are included. The data is centered around zero (mean subtracted), and a 30-minute rolling average is applied. The time index is converted to UTC. Since the buoys drift slightly, longitude and latitude coordinates are computed as the mean position over time.  
- **Current velocity observations**: Only "good" data points (based on quality flags) are used. Speed and direction are converted into u and v velocity components. If multiple depths are available, the velocities are averaged across depth. The time index is converted to UTC. Since only the date (not time) is provided, observations are assumed to be uniformly distributed throughout the day. Longitude and latitude are again computed as mean positions over time. 

| Data   | Source|  Citation | License | 
| -------- | ------- | ------- | ------- |
| Sea levels in measurement stations | Data from the stations K13a, J61, F3 platform and Europlatform is retrieved through the [Copernicus Marine Service (CMEMS, or Copernicus Marine Environmental Monitoring Service)](https://www.copernicus.eu/en/copernicus-services/marine). More specifically, the open download service dashboard, which can be found [here](https://marineinsitu.eu/dashboard/). The data from the three other stations has been retrieved from the Netherlands Enterprise Agency through the websites: [IJVA](https://offshorewind.rvo.nl/page/view/4c4cb8e3-a1c7-404f-917f-a2f6e0d8c803/wind-en-water-ijmuiden-ver), [DDW1A](https://offshorewind.rvo.nl/page/view/ac0e26d7-1943-417f-b0f8-6fc3452595c1/wind-en-water-doordewind) and [NWA](https://offshorewind.rvo.nl/page/view/500ae8a0-e3bc-467f-81fe-9196fe42413a/wind-en-water-nederwiek).  | Copernicus Marine Service, "Atlantic- European North West Shelf- Ocean In-Situ Near Real Time observations" (2024), [https://doi.org/10.48670/moi-00045](https://doi.org/10.48670/moi-00045). | See full license [here](https://marine.copernicus.eu/user-corner/service-commitments-and-licence). Excerpt: "The Licensee is hereby granted a worldwide, non exclusive, royalty free, perpetual licence, (subject to the terms and conditions of this agreement) to: (a) make and use such reasonable copies of Copernicus Marine Service Products for internal use and back up purposes; (b) modify, adapt, develop, create and distribute Value Added Products or Derivative Work from Copernicus Marine Service Products for any purpose; (c) redistribute, disseminate any Copernicus Marine Service Product in their original form via any media." |
| Current velocities in measurement stations | Data is retrieved through the [Copernicus Marine Service (CMEMS, or Copernicus Marine Environmental Monitoring Service)](https://www.copernicus.eu/en/copernicus-services/marine). More specifically, the open download service dashboard, which can be found [here](https://marineinsitu.eu/dashboard/).  | Copernicus Marine Service, "Atlantic- European North West Shelf- Ocean In-Situ Near Real Time observations" (2024), [https://doi.org/10.48670/moi-00045](https://doi.org/10.48670/moi-00045). | Same as above (CMEMS) |












OLD:
Several data sources contribute to this case, as outlined below. 

The following changes have been made to the data:

- **Water level observations**: Only data points marked as "good" according to quality flags are included. The data is centered around zero (mean subtracted), and a 30-minute rolling average is applied. The time index is converted to UTC. Since the buoys drift slightly, longitude and latitude coordinates are computed as the mean position over time.  
- **Current velocity observations**: Only "good" data points (based on quality flags) are used. Speed and direction are converted into u and v velocity components. If multiple depths are available, the velocities are averaged across depth. The time index is converted to UTC. Since only the date (not time) is provided, observations are assumed to be uniformly distributed throughout the day. Longitude and latitude are again computed as mean positions over time. 

| Data   | Source|  Citation | License | 
| -------- | ------- | ------- | ------- |
| Mesh | The mesh is developed by DHI. | Repository citation, see [the top](#hydrodynamic-model-of-the-southern-north-sea-multi-fidelity-extension) | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| Bathymetry | The bathymetry is based on: <br> 1: the EMODnet Bathymetry Digital Terrain Model (DTM) 2020. <br> 2: Rijkswaterstaat’s bathymetric measurements along the Dutch coasts <br> 3: FUGRO’s bathymetric measurements at the HKZ, HKN and HKW wind farm zones <br> 4: MMT SWEDEN AB’s bathymetric survey for the TNW wind farm zone <br> 5: GEOxyz’s bathymetric survey of IJmuiden Ver wind farm zone (alpha and beta) <br> 6: FUGRO’s bathymetric survey of IJmuiden Ver Wind Farm Zone (gamma). <br>The bathymetry data is interpolated onto the mesh. For the coarse meshes, the bathymetry is derived from the original mesh, see [Low-fidelity models](#low-fidelity-models). | 1: EMODnet Bathymetry Consortium (2020). EMODnet Digital Bathymetry (DTM 2020).EMODnet Bathymetry Consortium [https://doi.org/10.12770/bb6a87dd-e579-4036-abe1-e649cea9881a](https://doi.org/10.12770/bb6a87dd-e579-4036-abe1-e649cea9881a) <br>For the rest, more information can be found in: DHI, "Metocean Assessment Modelling Report, IJmuiden Ver Wind Farm Zone", Dec 2023, URL: [https://offshorewind.rvo.nl/file/download/bfa49f34-f894-4562-882f-eb1a8b7497e9/ijv_20231222-dhi-metocean-modelling.pdf](https://offshorewind.rvo.nl/file/download/bfa49f34-f894-4562-882f-eb1a8b7497e9/ijv_20231222-dhi-metocean-modelling.pdf) (accessed: 2024-11-13) | The data has been interpolated to the mesh resolution such that the original resolution is no longer represented nor reproduceable from the attached mesh. Hence, the mesh with the depth estimates is shared under the same licence as the rest of this repository, namely [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). |
| Wind and Air pressure | A subsampled version of the high-resolution ERA5+Weather Research & Forecasting model (WRF) data used for the [RVO project](https://offshorewind.rvo.nl/file/download/bfa49f34-f894-4562-882f-eb1a8b7497e9/ijv_20231222-dhi-metocean-modelling.pdf). The data is subsampled in space to 16km and temporally to hourly data.  | Repository citation, see [the top](#hydrodynamic-model-of-the-southern-north-sea-multi-fidelity-extension). | Only non-commercial use: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). |
| Boundary condition | A subsampled version of the high-resolution data from a regional model used for the [RVO project](https://offshorewind.rvo.nl/file/download/bfa49f34-f894-4562-882f-eb1a8b7497e9/ijv_20231222-dhi-metocean-modelling.pdf). The data is subsampled to 16 spatial points on the North boundary and 9 points in the South.  | Original citation: DHI, "DHI North Europe Hydrodynamic Model forced with ERA5 Validation Report," 2023. For citing the subsampled data, cite this repository, see [the top](#hydrodynamic-model-of-the-southern-north-sea-multi-fidelity-extension).  | Only non-commercial use: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). |
| Sea levels in measurement stations | Data from the stations K13a, J61, Cromer, Dover, F3 platform and Europlatform is retrieved through the [Copernicus Marine Service (CMEMS, or Copernicus Marine Environmental Monitoring Service)](https://www.copernicus.eu/en/copernicus-services/marine). More specifically, the open download service dashboard, which can be found [here](https://marineinsitu.eu/dashboard/). The data from the three other stations has been retrieved from the Netherlands Enterprise Agency through the websites: [IJVA](https://offshorewind.rvo.nl/page/view/4c4cb8e3-a1c7-404f-917f-a2f6e0d8c803/wind-en-water-ijmuiden-ver), [DDW1A](https://offshorewind.rvo.nl/page/view/ac0e26d7-1943-417f-b0f8-6fc3452595c1/wind-en-water-doordewind) and [NWA](https://offshorewind.rvo.nl/page/view/500ae8a0-e3bc-467f-81fe-9196fe42413a/wind-en-water-nederwiek).  | Copernicus Marine Service, "Atlantic- European North West Shelf- Ocean In-Situ Near Real Time observations" (2024), [https://doi.org/10.48670/moi-00045](https://doi.org/10.48670/moi-00045). | See full license [here](https://marine.copernicus.eu/user-corner/service-commitments-and-licence). Excerpt: "The Licensee is hereby granted a worldwide, non exclusive, royalty free, perpetual licence, (subject to the terms and conditions of this agreement) to: (a) make and use such reasonable copies of Copernicus Marine Service Products for internal use and back up purposes; (b) modify, adapt, develop, create and distribute Value Added Products or Derivative Work from Copernicus Marine Service Products for any purpose; (c) redistribute, disseminate any Copernicus Marine Service Product in their original form via any media." |
| Current velocities in measurement stations | Data is retrieved through the [Copernicus Marine Service (CMEMS, or Copernicus Marine Environmental Monitoring Service)](https://www.copernicus.eu/en/copernicus-services/marine). More specifically, the open download service dashboard, which can be found [here](https://marineinsitu.eu/dashboard/).  | Copernicus Marine Service, "Atlantic- European North West Shelf- Ocean In-Situ Near Real Time observations" (2024), [https://doi.org/10.48670/moi-00045](https://doi.org/10.48670/moi-00045). | Same as above (CMEMS) |