# Hydrodynamic model of the Southern North Sea: multi-fidelity meshes

This repository is a multi-fidelity extension of the [Southern North Sea MIKE 21
model](https://github.com/DHI/WaterBench-MIKE21HD-SouthernNorthSea). It provides
three coarser-resolution meshes for multi-fidelity studies. For background on
the model domain, input data, observations, and modelling approach, see the
[parent repository](https://github.com/DHI/WaterBench-MIKE21HD-SouthernNorthSea).

The multi-fidelity case is cited as:

> DHI. (2026). *Multi-fidelity Hydrodynamic model of the Southern North Sea: MIKE21 model
> setup, outputs and observation data* (1.0) [Data set]. Zenodo.
> https://doi.org/xx.xxx/zenodo.xxxxxx


## Technical overview

The case uses the MIKE 21 Flow Model FM, a two-dimensional depth-averaged
hydrodynamic model of the Southern North Sea. The domain covers the southern
North Sea and adjacent coasts. The model is driven by water-level and current
boundary conditions, wind, and air pressure. Outputs include surface elevation
and the two horizontal current-velocity components.

The three meshes in this repository have coarser resolutions than the
high-fidelity parent model and are intended for comparative and multi-fidelity
research. See the parent repository for further technical details and context.

This benchmark is intended for education and research, not operational
forecasting or safety-critical decisions.

## Fidelities

The original data has a mesh of 8566 elements. The three coarser models have 3540, 885, and 190 elements, respectively. Each model is generating 2 years of data with output resolution of 30 minutes, equaling 34943 time steps. In all three runs, the same solver settings are used. Note, that for the computation time, the original model was using subdomains, multiple threads and run on a GPU, whereas the coarse models were run on a laptop.

| Mesh | Mesh element size (km) | Output data size (GB) | Computation time (s) | Hardware used |
|---|---|---|---|---|
| Original (8566 elements) | 8.0 (1.9–12.7) | 3.61 | 2497 | NVIDIA A40 GPU, 6 MPI subdomains × 4 threads (MIKE 2024) |
| Mesh3500 (3540 elements) | 12.4 (1.1–75.8) | 1.50 | 8211 | Laptop, Intel Core i7-1365U, 1 subdomain × 1 thread (MIKE 2026) |
| Mesh900 (885 elements) | 24.8 (2.1–150.5) | 0.38 | 751 | Laptop, Intel Core i7-1365U, 1 subdomain × 1 thread (MIKE 2026) |
| Mesh200 (190 elements) | 53.5 (6.0–171.7) | 0.09 | 286 | Laptop, Intel Core i7-1365U, 1 subdomain × 1 thread (MIKE 2026) |


## Data overview

<table>
  <thead>
    <tr><th>Category</th><th>Specifics</th><th>Location</th></tr>
  </thead>
  <tbody>
    <tr><td rowspan="2">Meshes</td><td>Low fidelity</td><td>This repository (<a href="input/">input/</a>)</td></tr>
    <tr><td>High fidelity</td><td>This repository (<a href="input/">input/</a>)</td></tr>
    <tr><td rowspan="2">Model setups and logs</td><td>Low fidelity</td><td>This repository (<a href="model/">model/</a>)</td></tr>
    <tr><td>High fidelity</td><td>This repository (<a href="model/">model/</a>)</td></tr>
    <tr><td rowspan="2">Input</td><td>Boundary conditions</td><td>This repository (<a href="input/">input/</a>)</td></tr>
    <tr><td>Meteorological forcing</td><td><a href="https://doi.org/10.5281/zenodo.14929387">Zenodo – parent dataset</a></td></tr>
    <tr><td rowspan="2">Output data</td><td>Low fidelity</td><td><a href="https://doi.org/xx.xxx/zenodo.xxxxxx">Zenodo – multi-fidelity dataset</a></td></tr>
    <tr><td>High fidelity</td><td><a href="https://doi.org/10.5281/zenodo.14929387">Zenodo – parent dataset</a></td></tr>
  </tbody>
</table>

## High-fidelity output

High-fidelity output data from the parent model is not included in this
repository. Download it from the parent dataset on
[Zenodo](https://doi.org/10.5281/zenodo.14929387).

The parent dataset can be cited as:

> DHI. (2024). *Hydrodynamic model of the Southern North Sea: MIKE21 model
> setup, outputs and observation data* (1.0) [Data set]. Zenodo.
> https://doi.org/10.5281/zenodo.14929387

See the [LICENSE](LICENSE) file for usage conditions.

## Low-fidelity models
The low-fidelity models use the same input data (boundary conditions and meteorological forcings) 
as the high-fidelity model. 
