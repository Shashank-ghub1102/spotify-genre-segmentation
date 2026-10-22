# Spotify Genre Segmentation

Explore Spotify track metadata and audio features, then experiment with **K-Means clustering** and **PCA** to investigate whether songs with similar measurable characteristics group together. The notebook also includes a simple within-cluster nearest-song recommendation example.

> **Project status:** exploratory/student project. The current notebook is a baseline and should not be treated as a production-ready recommendation engine.

## Repository layout

The repository root contains `requirements.txt` and this project directory:

```text
spotify-genre-segmentation/
├── README.md
├── data/
│   └── spotify_genre_segmentation.csv
└── notebooks/
    └── spotify_genre_segmentation.ipynb
```

## Dataset

The CSV contains 32,833 rows and 23 columns, including playlist/track metadata, genre labels, popularity, and audio features. It is included here for project reproducibility. Please confirm the original dataset source and licence/terms before redistributing it elsewhere; this repository does not claim ownership of the underlying data.

## Setup and run

Run these commands from the **repository root**, not from this subdirectory.

Create and activate a virtual environment:

**Windows PowerShell**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies and open the notebook:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
jupyter notebook spotify-genre-segmentation/notebooks/spotify_genre_segmentation.ipynb
```

Use the virtual environment as the notebook kernel and run cells in order.

## Methods explored

1. Inspect data dimensions, types, missing values, and descriptive statistics.
2. Explore audio-feature distributions and correlations.
3. Standardise numeric features before clustering.
4. Compare K-Means cluster counts with inertia and silhouette scores.
5. Visualise a projection using PCA and inspect cluster summaries.
6. Experiment with nearest-song recommendations within a cluster.

## Important limitation

Unsupervised clustering only finds structure in the chosen feature representation. Do not use track IDs, album IDs, playlist IDs, names, or arbitrary encoded category labels as if they were continuous audio measurements. For a more defensible analysis, explicitly select a documented set of audio features (such as danceability, energy, loudness, speechiness, acousticness, instrumentalness, liveness, valence, tempo, and duration), scale those features, and keep genre labels for post-hoc interpretation rather than as model inputs. Confirm row alignment after removing duplicates or missing values.

Silhouette scores and PCA plots are diagnostics; they do not prove that clusters correspond to real-world genres or listener preferences.

## Tools

Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, and Jupyter Notebook.

## Author

Shashank — [GitHub](https://github.com/Shashank-ghub1102) · [LinkedIn](https://www.linkedin.com/in/shashank-r-b856b0336/)
