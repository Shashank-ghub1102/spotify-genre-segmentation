"""Train Spotify audio-feature clusters and export reproducible artifacts.

Run from the repository root:
    python spotify-genre-segmentation/scripts/export_results.py
"""
from pathlib import Path
import json
import warnings

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")
RANDOM_STATE = 42
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "spotify_genre_segmentation.csv"
RESULTS_DIR = ROOT / "results"
MODELS_DIR = ROOT / "models"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)

if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

df = pd.read_csv(DATA_PATH)
df = df.drop_duplicates().reset_index(drop=True).copy()
candidate_features = [
    "danceability", "energy", "loudness", "speechiness", "acousticness",
    "instrumentalness", "liveness", "valence", "tempo", "duration_ms",
]
features = [
    col for col in candidate_features
    if col in df.columns and pd.api.types.is_numeric_dtype(df[col])
]
if len(features) < 2:
    raise ValueError(f"Expected at least two numeric audio features; found {features}")

valid = df[features].notna().all(axis=1)
dropped_missing = int((~valid).sum())
df = df.loc[valid].reset_index(drop=True)
X = df[features].astype(float)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

metrics = []
# Use one fixed, shared index sample for silhouette evaluation across all k values.
# This makes the k comparison reproducible and fair.
rng = np.random.default_rng(RANDOM_STATE)
sample_size = min(3000, len(X_scaled))
silhouette_indices = rng.choice(len(X_scaled), size=sample_size, replace=False)
X_silhouette = X_scaled[silhouette_indices]
for k in range(2, min(8, len(X_scaled) - 1) + 1):
    model = KMeans(n_clusters=k, random_state=RANDOM_STATE, n_init=10)
    labels = model.fit_predict(X_scaled)
    score = silhouette_score(X_silhouette, labels[silhouette_indices])
    metrics.append({
        "n_clusters": k,
        "inertia": float(model.inertia_),
        "sampled_silhouette_score": float(score),
        "silhouette_sample_size": sample_size,
    })

metrics_df = pd.DataFrame(metrics)
if metrics_df.empty:
    raise ValueError("Not enough rows to evaluate K-Means with k >= 2")
metrics_df.to_csv(RESULTS_DIR / "clustering_metrics.csv", index=False)
best_k = int(metrics_df.loc[metrics_df["sampled_silhouette_score"].idxmax(), "n_clusters"])

kmeans = KMeans(n_clusters=best_k, random_state=RANDOM_STATE, n_init=10)
labels = kmeans.fit_predict(X_scaled)
df["Cluster"] = labels
final_score = silhouette_score(X_silhouette, labels[silhouette_indices])
df.to_csv(RESULTS_DIR / "clustered_tracks.csv", index=False)

cluster_summary = df.groupby("Cluster")[features].agg(["mean", "median", "std"])
cluster_summary.columns = [f"{feature}_{stat}" for feature, stat in cluster_summary.columns]
cluster_summary.insert(0, "track_count", df.groupby("Cluster").size())
cluster_summary.reset_index().to_csv(RESULTS_DIR / "cluster_summary.csv", index=False)

genre_col = next((c for c in df.columns if c.lower() == "playlist_genre"), None)
if genre_col:
    pd.crosstab(df["Cluster"], df[genre_col].fillna("Unknown"), normalize="index").to_csv(
        RESULTS_DIR / "genre_distribution_by_cluster.csv"
    )

pca = PCA(n_components=2, random_state=RANDOM_STATE)
coords = pca.fit_transform(X_scaled)
plt.figure(figsize=(10, 7))
scatter = plt.scatter(coords[:, 0], coords[:, 1], c=labels, s=8, alpha=0.55, cmap="tab10")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title(f"Spotify Audio-Feature Clusters (K-Means, k={best_k})")
plt.colorbar(scatter, label="Cluster")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "cluster_visualization.png", dpi=180)
plt.close()

plt.figure(figsize=(9, 5))
plt.plot(metrics_df["n_clusters"], metrics_df["inertia"], marker="o", label="Inertia")
plt.xlabel("Number of clusters (k)")
plt.ylabel("Inertia")
plt.title("K-Means Inertia by Cluster Count")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "elbow_curve.png", dpi=180)
plt.close()

# Save preprocessing and model separately so the scaler is reused at inference.
joblib.dump(scaler, MODELS_DIR / "scaler.joblib")
joblib.dump(kmeans, MODELS_DIR / "kmeans_model.joblib")
joblib.dump(
    {"features": features, "random_state": RANDOM_STATE, "selected_k": best_k},
    MODELS_DIR / "model_metadata.joblib",
)

summary = {
    "dataset_rows_after_cleaning": int(len(df)),
    "dataset_columns": int(df.shape[1] - 1),
    "rows_dropped_for_missing_audio_features": dropped_missing,
    "features_used": features,
    "selected_k": best_k,
    "sampled_silhouette_score": float(final_score),
    "inertia": float(kmeans.inertia_),
    "pca_variance_explained_2_components": float(pca.explained_variance_ratio_.sum()),
    "silhouette_sample_size": sample_size,
    "note": "Exploratory clustering; cluster IDs are arbitrary and do not equal genres.",
}
(RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
(RESULTS_DIR / "SUMMARY.txt").write_text(
    "\n".join([
        "Spotify Genre Segmentation — run summary",
        f"Rows analysed: {summary['dataset_rows_after_cleaning']:,}",
        f"Audio features: {len(features)} ({', '.join(features)})",
        f"Selected clusters (k): {best_k}",
        f"Sampled silhouette score: {final_score:.4f}",
        f"Inertia: {kmeans.inertia_:.2f}",
        f"PCA variance explained (2 components): {summary['pca_variance_explained_2_components']:.2%}",
        "",
        "Interpretation: clustering is exploratory; cluster IDs are arbitrary,",
        "and a silhouette score is a diagnostic, not proof of genre separation.",
    ]) + "\n",
    encoding="utf-8",
)
print(json.dumps(summary, indent=2))
print(f"Exported results to: {RESULTS_DIR}")
print(f"Saved model and scaler to: {MODELS_DIR}")
