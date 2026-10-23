# Run Spotify Genre Segmentation in Google Colab

This project does not use GitHub Actions. Run the notebook or export script manually in Colab.

## Quick start

1. Open the repository's [export script](https://github.com/Shashank-ghub1102/spotify-genre-segmentation/blob/main/spotify-genre-segmentation/scripts/export_results.py) and download it.
2. Download the dataset from [spotify_genre_segmentation.csv](https://github.com/Shashank-ghub1102/spotify-genre-segmentation/blob/main/spotify-genre-segmentation/data/spotify_genre_segmentation.csv). For this private repository, be signed in to GitHub.
3. In Colab, run this cell and upload both downloaded files when prompted:

```python
from google.colab import files
uploaded = files.upload()
```

4. Run this cell. The upload filenames should be exactly `export_results.py` and `spotify_genre_segmentation.csv`.

```python
from pathlib import Path
import shutil

project = Path("/content/spotify-genre-segmentation")
(project / "scripts").mkdir(parents=True, exist_ok=True)
(project / "data").mkdir(parents=True, exist_ok=True)

shutil.copy("/content/export_results.py", project / "scripts/export_results.py")
shutil.copy("/content/spotify_genre_segmentation.csv", project / "data/spotify_genre_segmentation.csv")
```

5. Install dependencies and run the exporter:

```python
%pip -q install joblib scikit-learn pandas numpy matplotlib
!python /content/spotify-genre-segmentation/scripts/export_results.py
```

6. Package only the generated results and model artifacts (not Colab's `.config` or sample-data folders):

```python
from pathlib import Path
import zipfile
from google.colab import files

project = Path("/content/spotify-genre-segmentation")
archive = Path("/content/spotify_results_and_models.zip")
with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
    for folder in ("results", "models"):
        for path in (project / folder).rglob("*"):
            if path.is_file():
                z.write(path, path.relative_to(project))
files.download(str(archive))
```

## Outputs

- `results/clustered_tracks.csv`: input tracks with cluster IDs.
- `results/clustering_metrics.csv`: inertia and sampled silhouette scores for k=2..8.
- `results/cluster_summary.csv`: feature statistics per cluster.
- `results/genre_distribution_by_cluster.csv`: genre proportions per cluster.
- `results/cluster_visualization.png` and `results/elbow_curve.png`: plots.
- `results/summary.json` and `results/SUMMARY.txt`: run summary.
- `models/kmeans_model.joblib`, `models/scaler.joblib`, `models/model_metadata.joblib`: saved fitted model and preprocessing.

The current run selected k=2 with a sampled silhouette score of about 0.1741. This is a weak separation score; treat the clusters as exploratory rather than as validated music genres. The IDs are arbitrary.

The archive is for downloading and reviewing. It does not automatically upload the files back to GitHub. Upload desired artifacts to the repository manually, or use Git from your own machine.
