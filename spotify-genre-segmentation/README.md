# Spotify Genre Segmentation

Explore Spotify track metadata and audio features, then experiment with **K-Means clustering** and **PCA** to investigate whether songs with similar measurable characteristics group together. The notebook also includes a simple within-cluster nearest-song recommendation example.

> **Project status:** exploratory/student project. The notebook is a baseline, not a production-ready recommendation engine. Before interpreting the clusters as meaningful music genres, review the feature-selection caveat below and rerun the experiments.

## What this project explores

- Inspect and summarise a Spotify playlist-track dataset.
- Explore numeric feature distributions and correlations.
- Standardise candidate features before clustering.
- Compare K-Means cluster counts with inertia (elbow method) and silhouette scores.
- Use PCA to visualise high-dimensional data in two dimensions.
- Examine cluster sizes and genre distributions, and try a basic nearest-song recommendation function.

## Dataset

The supplied CSV contains **32,833 rows and 23 columns**. It includes track and playlist metadata, playlist genre/subgenre labels, popularity, and audio features such as danceability, energy, loudness, acousticness, instrumentalness, valence, tempo, and duration.

The dataset is included at `data/spotify_genre_segmentation.csv` for reproducibility in this project. Please check the original dataset's source and license/terms before redistributing it elsewhere; this repository does not claim ownership of the underlying data.

## Repository structure

```text
spotify-genre-segmentation/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── spotify_genre_segmentation.csv
├── notebooks/
│   └── spotify_genre_segmentation.ipynb
└── outputs/
    └── figures/          # Save exported plots here (not tracked by Git)
```

## Setup

Python 3.10 or newer is recommended.

### 1. Clone the repository

```bash
git clone https://github.com/<YOUR-USERNAME>/spotify-genre-segmentation.git
cd spotify-genre-segmentation
```

Replace `<YOUR-USERNAME>` with your GitHub username after creating the repository.

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Launch the notebook

From the repository root:

```bash
jupyter notebook notebooks/spotify_genre_segmentation.ipynb
```

Select the active Python environment as the notebook kernel and run the cells from top to bottom. The notebook loads the CSV from `data/` using a project-relative path, not a machine-specific `E:/Downloads` path.

## Method overview

1. **Load and inspect:** dimensions, data types, missing values, and descriptive statistics.
2. **Explore:** feature distributions, box plots, and a correlation heatmap.
3. **Prepare features:** remove duplicate rows, handle missing values, and scale the selected matrix.
4. **Cluster:** fit K-Means for a range of cluster counts and compare inertia and silhouette scores.
5. **Visualise and inspect:** project the data into two PCA components and inspect cluster summaries.
6. **Recommend:** find nearby points among songs assigned to the same cluster.

## Important limitation to address

The current notebook encodes several text metadata columns with `LabelEncoder` and then selects all numeric columns for clustering. That can inadvertently treat identifiers and arbitrary category codes (for example track IDs, album IDs, playlist IDs, or names) as meaningful distances. **These should not be used as continuous clustering features.**

For a more defensible model, explicitly select audio features (for example `danceability`, `energy`, `loudness`, `speechiness`, `acousticness`, `instrumentalness`, `liveness`, `valence`, `tempo`, and `duration_ms`), decide carefully how to handle `key` and `mode`, scale those features, and rerun the evaluation. Keep genre labels for post-hoc interpretation rather than using them as inputs when the goal is unsupervised clustering.

Also verify that the rows used for PCA, cluster labels, and genre comparisons stay aligned after duplicate or missing-row removal. Treat silhouette scores as diagnostics, not proof that clusters correspond to real-world genres or listener preferences.

## Tools

- Python
- pandas and NumPy
- Matplotlib and Seaborn
- scikit-learn (StandardScaler, K-Means, PCA, silhouette metrics)
- Jupyter Notebook

## Reproducibility notes

- The notebook sets `random_state=42` for K-Means.
- Results can vary with dependency versions and changes to the feature set.
- No claim is made that this notebook has been fully benchmarked or deployed as an application.

## Next improvements

- Use an explicit, documented list of audio features for clustering.
- Return track names and artists in recommendations, not only row indices.
- Save key plots to `outputs/figures/` and include a few representative results in this README.
- Add a small evaluation script or tests for feature selection and recommendation output.

## Author

**Shashank** — B.Tech Data Science student.

- GitHub: [Shashank-ghub1102](https://github.com/Shashank-ghub1102)
- LinkedIn: [Profile](https://www.linkedin.com/in/shashank-r-b856b0336/)
