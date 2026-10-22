# Spotify Genre Segmentation

An exploratory unsupervised-learning project using Spotify track metadata, selected audio features, K-Means clustering, PCA visualisation, and a nearest-track recommendation example. Genre labels are used only for post-hoc interpretation.

> **Status:** exploratory student project, not a production recommendation engine.

## Repository layout

```text
spotify-genre-segmentation/
├── data/spotify_genre_segmentation.csv
├── notebooks/spotify_genre_segmentation.ipynb
├── scripts/export_results.py
├── results/                       # generated when the export script runs
│   ├── clustered_tracks.csv
│   ├── clustering_metrics.csv
│   ├── cluster_summary.csv
│   ├── genre_distribution_by_cluster.csv
│   ├── cluster_visualization.png
│   ├── elbow_curve.png
│   ├── summary.json
│   └── SUMMARY.txt
└── models/                        # generated when the export script runs
    ├── kmeans_model.joblib
    ├── scaler.joblib
    └── model_metadata.joblib
```

## Dataset

The included dataset has 32,833 rows and 23 columns. Please verify the original dataset's source and licence before redistributing it elsewhere.

## Run the analysis and export artifacts

Run commands from the repository root. No GitHub Actions workflow is required; artifacts are generated locally.

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r spotify-genre-segmentation/requirements.txt
python spotify-genre-segmentation/scripts/export_results.py
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r spotify-genre-segmentation/requirements.txt
python spotify-genre-segmentation/scripts/export_results.py
```

The script writes CSV results, diagnostic plots, a JSON/text run summary, and reusable model/scaler files to `spotify-genre-segmentation/results/` and `spotify-genre-segmentation/models/`.

## Artifact meanings

- **clustered_tracks.csv** — source rows with a `Cluster` assignment.
- **clustering_metrics.csv** — inertia and sampled silhouette scores for tested values of k.
- **cluster_summary.csv** — track counts and feature means, medians, and standard deviations by cluster.
- **genre_distribution_by_cluster.csv** — post-hoc genre proportions within each cluster, when the genre column exists.
- **cluster_visualization.png** — PCA projection coloured by assigned cluster.
- **elbow_curve.png** — inertia against cluster count.
- **kmeans_model.joblib** — fitted K-Means model.
- **scaler.joblib** — fitted StandardScaler; transform future data with this same scaler before predicting.
- **model_metadata.joblib** — feature order and selected cluster count.

Generated outputs are not committed automatically. After running the script, inspect the artifacts and commit the result files you want to share. Model files are reproducible from the data and script, so they can be regenerated rather than committed if repository size is a concern.

## Method and limitations

The script selects available numeric audio features from danceability, energy, loudness, speechiness, acousticness, instrumentalness, liveness, valence, tempo, and duration_ms. It drops duplicate rows and rows missing selected audio features, scales inputs, compares K-Means values of k from 2 to 8, and selects k by the highest sampled silhouette score. PCA is for visualisation only.

Cluster IDs are arbitrary and do not equal music genres. Silhouette scores and PCA plots are diagnostics, not proof of meaningful genre separation. The model is a baseline for learning and experimentation, not a validated recommendation engine.

## Tools

Python, pandas, NumPy, Matplotlib, scikit-learn, joblib, and Jupyter Notebook.

## Author

Shashank — [GitHub](https://github.com/Shashank-ghub1102) · [LinkedIn](https://www.linkedin.com/in/shashank-r-b856b0336/)
