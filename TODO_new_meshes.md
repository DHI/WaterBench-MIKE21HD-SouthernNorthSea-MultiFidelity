# To do: switch to the new meshes (Mesh300, Mesh500, Mesh1100, Mesh3000)

Excluded from the Zenodo zip (`.publish/zip_repo.py`). Delete it when everything is ticked off.

## Already updated (placeholders where results are missing)

- [x] `model/DWF_HD_Setup_1100.m21fm`, `model/DWF_HD_Setup_3000.m21fm`: `minimum_depth` was 1.8866439 (Mesh300's maximum),
      which would have clipped 3 nodes in Mesh1100 and 14 in Mesh3000. Now set to each mesh's own maximum
      (3.0976262 and 6.4196606), so no clipping. Mesh300 and Mesh500 were already fine.
- [x] `README.md`: four coarse meshes, element counts and sizes, figure captions, bathymetry method. Mesh300 row filled in.
- [x] `model/README.md`, `output/README.md`, `output_sample/README.md`, `.preprocessing/README.md`: new names.
- [x] `.publish/zip_output.py`: new output file names. `.publish/zenodo_text.md`: new element counts.
- [x] `.gitignore`: all `output/**/Area_*.dfsu`, plus MIKE run artefacts (`- Result Files/`, `._spi_`).
- [x] `code/compare_models.ipynb`: new file names and mesh names, plot widths follow the number of models.
- [x] `.preprocessing/make_mesh_ready.ipynb`: writes the meshes straight to `input/`.
- [x] `.preprocessing/make_samples.ipynb`: description now matches the sampled period (2022-01-03 to 2022-01-11).

## When the simulations finish

- [x] Move `Area_<mesh>.dfsu` and `Points_<mesh>.dfs0` from `model/DWF_HD_Setup_<mesh>.m21fm - Result Files/` to
      `output/` (done for Mesh300). Keep `DWF_HD_Setup_<mesh>.log` in `model/`. Delete the `- Result Files/` folders
      and `._spi_` files.
- [ ] `README.md`, Fidelities table: fill in `XX` for output data size (GB, Area + Points) and computation time
      (s, "Overall Timings" total in the log) for Mesh500, Mesh1100 and Mesh3000. Check the hardware column if a run
      was not on the laptop. The README-to-PDF workflow skips rendering while `XX` is present.
- [ ] `.publish/zenodo_text.md`: replace `~XX GB` with the total size of the output zip.
- [x] Run `.preprocessing/make_samples.ipynb` to make `output_sample/Area_{300,500,1100,3000}.dfsu`.
- [x] Run `code/compare_models.ipynb` (with `use_sample = True` and `False`). Its saved outputs still show the old
      meshes. This regenerates `figures/surface_elevation_comparison.png`.
- [ ] Check the skill numbers quoted anywhere outside the notebook (none found so far).

## Decisions / clean-up before publishing

- [x] `figures/meshes_comparison.png` is written by **both** `make_mesh_ready.ipynb` (bathymetry, 5 panels) and
      `compare_models.ipynb` (mesh lines from the dfsu). Choose one and remove the `savefig` from the other.
- [ ] Delete the old files: `model/old/` (tracked in git), `output/old/`, `output_sample/Area_{200,900,3500}.dfsu`.
      `zip_repo.py` would otherwise include `model/old/` and the old samples in the Zenodo zip.
- [ ] `.preprocessing/create_mesh.ipynb` is superseded and points to `./old_meshes/`, which no longer exists. Delete it,
      together with `.preprocessing/raw_meshes/Mesh_{200,900,3500}_wopenbound.mesh`?
- [x] `.preprocessing/original_bathy.xyz` and `.preprocessing/raw_meshes/original_bathy.xyz`: two copies, keep one.
- [x] Lowestoft output point has `x = 3.189, y = 1.75` (outside the domain; should be about 1.75 E, 52.47 N) in all
      setups, including the original. There is no Lowestoft observation, so either fix the coordinates or remove the
      point. Changing it mid-way makes the Points files differ between meshes, so decide before the remaining runs. Decision made: Do nothing, ignore this
- [ ] Run the `review-waterbench-case` skill as a final check.
