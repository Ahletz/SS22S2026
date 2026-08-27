from pathlib import Path

import kagglehub


# Download latest version into this project folder.
destination = Path(__file__).resolve().parent / "jurassic-park-the-exhaustive-dinosaur-dataset"
path = kagglehub.dataset_download(
    "kjanjua/jurassic-park-the-exhaustive-dinosaur-dataset",
    output_dir=str(destination),
)

print("Path to dataset files:", path)
