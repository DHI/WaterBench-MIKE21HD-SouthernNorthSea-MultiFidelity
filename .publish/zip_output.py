import zipfile

# This is the case name of the WaterBench case, e.g. "MIKE21HD-Oresund"
case_name = "MIKE21HD-SouthernNorthSea-MultiFidelity"

# This is the path where the output files are located, e.g. "./output".
# The folder should contain the actual data and a README.md specifying how to cite the WaterBench case.
path_output = "./output"

# Files in path_output to include in the zip.
files = [
    "Area_3500.dfsu",
    "Area_900.dfsu",
    "Area_200.dfsu",
    "Points_3500.dfs0",
    "Points_900.dfs0",
    "Points_200.dfs0",
    "README.md",
]

# This is the path where the zip file will be created, e.g. ".publish/MIKE21HD-Oresund-output.zip"
# before uploading to github the .zip file should be removed. It will only be uploaded to Zenodo.
zip_fn = f".publish/{case_name}-output.zip"


def zip_repo():
    with zipfile.ZipFile(zip_fn, "w") as z:
        for fn in files:
            z.write(f"{path_output}/{fn}", arcname=fn)
    print(f"Zip file created: {zip_fn}")


if __name__ == "__main__":
    zip_repo()
