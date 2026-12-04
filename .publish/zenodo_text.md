# Multi-fidelity Hydrodynamic model of the Southern North Sea: MIKE21 model setup, outputs and observation data

## Description

**MIKE 21 Flow Model FM** is a hydrodynamic modeling system based on a flexible mesh approach, used for oceanographic, coastal, and estuarine applications. This repository is a multi-fidelity extension of the WaterBench case *Hydrodynamic model of the Southern North Sea* (https://doi.org/10.5281/zenodo.24684155). It includes four coarser-resolution model setups (meshes with 3074, 1105, 506 and 286 elements, compared to 8566 elements in the original model) and their 2-year simulation results, as well as observational data and code for comparing the models.

This dataset is part of the **WaterBench** series by DHI, supporting open research on water-related challenges. It is intended for **educational and research purposes only**, such as multi-fidelity modelling, surrogate modelling, model validation and machine learning applications. **Results must not be used for decision-making.**

Files:

* **README**. Description of dataset with details on citations, data processing, and background information.
* **MIKE21HD-SouthernNorthSea-MultiFidelity-repo.zip**: model setups for all four meshes, meshes, boundary conditions, observational data, output samples, and code for comparing the models.
* **MIKE21HD-SouthernNorthSea-MultiFidelity-output.zip**: 2-years model result files `Area_<mesh>.dfsu` and `Points_<mesh>.dfs0` for the four coarse meshes (~2.1 GB).

Wind forcing and the high-fidelity model output are available from the parent dataset: https://doi.org/10.5281/zenodo.24684155

## DOI

10.5281/zenodo.24322194

## Contributors

* Freja Petersen

## Publication date

YYYY-MM-DD

## Funding

Danish Ministry of Higher Education and Science

## Software

https://github.com/DHI/WaterBench-MIKE21HD-SouthernNorthSea-MultiFidelity
