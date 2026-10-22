# Spotify Genre Segmentation

An exploratory Python project using K-Means clustering and PCA to study patterns in Spotify track audio features and experiment with nearest-song recommendations.

> **Status:** Student project / exploratory baseline. Results should be interpreted cautiously; clusters are not automatically equivalent to human-defined genres.

## Project contents

The notebook, dataset, and detailed project notes currently live inside the `spotify-genre-segmentation/` subdirectory. The dependency file is in the repository root.

- [Detailed project README](spotify-genre-segmentation/README.md)
- [Jupyter notebook](spotify-genre-segmentation/notebooks/spotify_genre_segmentation.ipynb)
- [Dataset CSV](spotify-genre-segmentation/data/spotify_genre_segmentation.csv)
- [Python requirements](requirements.txt)

## Run locally

From the repository root:

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter notebook spotify-genre-segmentation/notebooks/spotify_genre_segmentation.ipynb
```

**macOS / Linux**
```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook spotify-genre-segmentation/notebooks/spotify_genre_segmentation.ipynb
```

Run the notebook cells in order. The dataset is stored under the project subdirectory, so paths in the notebook should be interpreted relative to that layout.

## Methods explored

- Exploratory data analysis and feature distributions
- Standardisation of numerical audio features
- K-Means clustering and cluster-count diagnostics
- PCA for two-dimensional visualisation
- Cluster summaries and a simple nearest-song recommendation example

## Interpretation and limitations

This is an unsupervised learning exercise, not a production recommendation engine. Track metadata, identifiers, and genre labels should not be treated as continuous audio features. For meaningful clustering, use a clearly defined list of audio features, keep genre labels out of model training when evaluating unsupervised groups, and verify that preprocessing keeps row indices and labels aligned. Silhouette scores are diagnostics, not proof that clusters represent meaningful genres or listener preferences.

The dataset is included for project reproducibility. Confirm the original dataset source and its licence/terms before redistributing it.

## Tech stack

Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, Jupyter Notebook.

## Author

Shashank — [GitHub](https://github.com/Shashank-ghub1102) · [LinkedIn](https://www.linkedin.com/in/shashank-r-b856b0336/)
