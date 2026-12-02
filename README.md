# Spotify Genre Segmentation

An exploratory unsupervised-learning project using 32,833 Spotify tracks, ten selected numerical audio features, K-Means clustering, PCA visualisation, and a nearest-track recommendation example. Genre labels are used only for post-hoc interpretation, not model fitting.

> **Project status:** Exploratory student project, not a production recommendation engine. The baseline has weak cluster separation, so clusters should not be described as validated music genres.

## Workflow

1. Load and inspect the track dataset.
2. Remove duplicate records and rows with missing selected audio features.
3. Standardise ten numerical audio features.
4. Fit K-Means for cluster counts k = 2 through 8.
5. Compare inertia and sampled silhouette scores.
6. Select the best tested k by sampled silhouette score.
7. Use PCA to visualise the clusters in two dimensions.
8. Summarise cluster characteristics and compare genre proportions after clustering.
9. Demonstrate nearest-track similarity using scaled audio features.

## Dataset and features

The included dataset contains 32,833 rows after cleaning. The baseline uses these ten numeric features when present:

- danceability
- energy
- loudness
- speechiness
- acousticness
- instrumentalness
- liveness
- valence
- tempo
- duration_ms

Genre labels are excluded from model fitting and are used only for post-hoc interpretation. Confirm the original dataset source and licence/redistribution conditions before redistributing the CSV.

## Baseline results

The checked baseline run produced:

| Measure | Result |
|---|---:|
| Tracks analysed | 32,833 |
| Audio features | 10 |
| Tested cluster counts | 2–8 |
| Selected k | 2 |
| Sampled silhouette score | 0.1705 |
| Silhouette sample size | 3,000 |
| Inertia | 283,346.88 |
| Variance explained by first 2 PCA components | 36.97% |

A silhouette score around 0.17 indicates weak separation. The two clusters overlap visibly in the PCA plot. The chosen k is only the best among the tested values under this metric; it does not demonstrate that the dataset contains two meaningful genres.

## Repository structure

```text
.
├── README.md
├── COLAB.md
├── requirements.txt
└── spotify-genre-segmentation/
    ├── data/
    │   └── spotify_genre_segmentation.csv
    ├── notebooks/
    │   └── spotify_genre_segmentation.ipynb
    ├── scripts/
    │   └── export_results.py
    ├── results/
    │   ├── clustered_tracks.csv
    │   ├── clustering_metrics.csv
    │   ├── cluster_summary.csv
    │   ├── genre_distribution_by_cluster.csv
    │   ├── cluster_visualization.png
    │   ├── elbow_curve.png
    │   ├── summary.json
    │   └── SUMMARY.txt
    └── models/
        ├── kmeans_model.joblib
        ├── scaler.joblib
        └── model_metadata.joblib
```

## Run locally

Use Python 3.10 or newer.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python spotify-genre-segmentation/scripts/export_results.py
```

macOS/Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python spotify-genre-segmentation/scripts/export_results.py
```

The exporter recreates the CSV reports, plots, and fitted model artifacts. See [COLAB.md](COLAB.md) for Google Colab instructions.

## Generated outputs

- `clustered_tracks.csv`: input records with assigned cluster labels.
- `clustering_metrics.csv`: inertia and sampled silhouette scores for k = 2 through 8.
- `cluster_summary.csv`: per-cluster feature summaries.
- `genre_distribution_by_cluster.csv`: post-hoc genre proportions by cluster, if a genre column exists.
- `cluster_visualization.png`: PCA projection coloured by cluster.
- `elbow_curve.png`: inertia by cluster count.
- `summary.json` and `SUMMARY.txt`: run metadata and key results.
- `models/`: saved K-Means estimator, scaler, and feature metadata.

## Limitations and responsible interpretation

- K-Means assumes distance-based, roughly compact clusters and can be sensitive to scaling and outliers.
- PCA is a 2D projection; it does not preserve all information from the ten-dimensional feature space.
- The sampled silhouette score is a diagnostic, not proof of useful segmentation.
- Cluster identifiers are arbitrary and do not map directly to human-defined music genres.
- The nearest-track example is a similarity demonstration, not a production recommender or evidence of user preference.
- Results depend on the dataset, selected features, preprocessing, and random seed.

## Tech stack

Python, pandas, NumPy, scikit-learn, Matplotlib, Seaborn, Joblib, Jupyter Notebook.

## Author

Shashank — [GitHub](https://github.com/Shashank-ghub1102) · [LinkedIn](https://www.linkedin.com/in/shashank-r-b856b0336/)
