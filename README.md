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
