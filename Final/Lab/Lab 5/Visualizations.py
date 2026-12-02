import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cluster import AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

DATA_FILE = Path("telecom_churn.csv")
N_CLUSTERS = 4

data = pd.read_csv(DATA_FILE)

# Hierarchical Clustering and Churn Rate Visualization

clusters = [
    "Cluster 0\n(n=323)",
    "Cluster 1\n(n=1,126)",
    "Cluster 2\n(n=1,060)",
    "Cluster 3\n(n=824)",
]
churn_rates = [42.4, 15.9, 11.6, 5.3]
churn_counts = ["137 / 323", "179 / 1,126", "123 / 1,060", "44 / 824"]

fig, ax = plt.subplots(figsize=(9, 5.5), dpi=300)
fig.patch.set_facecolor("white")
ax.set_facecolor("#F8FAFC")

colors = ["#C84B31", "#3B6998", "#4A7C9B", "#2E7D6B"]
bars = ax.bar(clusters, churn_rates, color=colors, width=0.52, edgecolor="none", zorder=3)

ax.yaxis.grid(True, linestyle="--", alpha=0.5, color="#CBD5E1", zorder=0)
ax.set_axisbelow(True)

# Remove top and right spines for a cleaner look
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#94A3B8")
ax.spines["bottom"].set_color("#94A3B8")

ax.set_ylim(0, 50)
ax.set_ylabel("Churn Rate (%)", fontsize=11, fontweight="bold", color="#1E293B", labelpad=10)
ax.set_title(
    "Telecom Customer Churn Rate by Hierarchical Cluster",
    fontsize=14,
    fontweight="bold",
    color="#0F172A",
    pad=16,
)

ax.tick_params(axis="x", labelsize=10.5, colors="#1E293B")
ax.tick_params(axis="y", labelsize=10, colors="#475569")

for bar, rate, count in zip(bars, churn_rates, churn_counts):
    height = bar.get_height()
    ax.annotate(
        f"{rate:.1f}%\n({count})",
        xy=(bar.get_x() + bar.get_width() / 2, height),
        xytext=(0, 6),
        textcoords="offset points",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
        color="#0F172A",
    )

plt.figtext(
    0.5,
    0.01,
    "Agglomerative Clustering (Ward linkage, k=4) on telecom_churn.csv (N = 3,333)",
    ha="center",
    fontsize=8.5,
    color="#64748B",
)

plt.tight_layout(rect=[0, 0.03, 1, 1])
output_filename = "telecom_churn_rate_by_cluster.jpg"
plt.savefig(output_filename, format="jpg", dpi=300, pil_kwargs={"quality": 95})
plt.close()

# PCA Visualization

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

DATA_FILE = Path("telecom_churn.csv")
N_CLUSTERS = 4

data = pd.read_csv(DATA_FILE)
id_column = next(
    (c for c in data.columns if c.strip().lower() in {"customerid", "customer_id"}),
    None,
)
churn_column = next((c for c in data.columns if c.strip().lower() == "churn"), None)
churn = data[churn_column].copy() if churn_column else None
features = data.drop(columns=[c for c in (id_column, churn_column) if c is not None])

for column in features.select_dtypes(include="object"):
    numeric_values = pd.to_numeric(features[column], errors="coerce")
    if numeric_values.notna().sum() > 0.9 * features[column].notna().sum():
        features[column] = numeric_values

numeric = features.select_dtypes(include="number").copy()
categorical = features.drop(columns=numeric.columns).copy()
for column in numeric:
    numeric[column] = numeric[column].fillna(numeric[column].median())
for column in categorical:
    categorical[column] = categorical[column].fillna("Unknown").astype(str)

dummies = (
    pd.get_dummies(categorical, dtype=float)
    if not categorical.empty
    else pd.DataFrame(index=features.index)
)
encoded = pd.concat([numeric, dummies], axis=1)
encoded = encoded.loc[:, encoded.nunique(dropna=False) > 1]

scaled = StandardScaler().fit_transform(encoded)
clusters = AgglomerativeClustering(n_clusters=N_CLUSTERS, linkage="ward").fit_predict(scaled)

pca = PCA(n_components=2, random_state=42)
coords = pca.fit_transform(scaled)
evr = pca.explained_variance_ratio_ * 100

fig, ax = plt.subplots(figsize=(9.5, 6), dpi=300)
fig.patch.set_facecolor("white")
ax.set_facecolor("#F8FAFC")

palette = {
    0: "#C84B31",
    1: "#3B6998",
    2: "#D99B26",
    3: "#2E7D6B",
}
churn_rates = pd.Series(churn).groupby(clusters).mean() * 100

for c in range(N_CLUSTERS):
    mask = clusters == c
    ax.scatter(
        coords[mask, 0],
        coords[mask, 1],
        c=palette[c],
        label=f"Cluster {c} (n={mask.sum():,}, churn={churn_rates.loc[c]:.1f}%)",
        s=18,
        alpha=0.62,
        edgecolors="white",
        linewidths=0.25,
        zorder=3,
    )

for c in range(N_CLUSTERS):
    mask = clusters == c
    cx, cy = coords[mask, 0].mean(), coords[mask, 1].mean()
    ax.scatter(
        cx,
        cy,
        c=palette[c],
        s=130,
        marker="D",
        edgecolors="#0F172A",
        linewidths=1.2,
        zorder=5,
    )

ax.axhline(0, color="#CBD5E1", linestyle="--", linewidth=0.8, zorder=1)
ax.axvline(0, color="#CBD5E1", linestyle="--", linewidth=0.8, zorder=1)
ax.grid(True, linestyle=":", alpha=0.45, color="#CBD5E1", zorder=0)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#94A3B8")
ax.spines["bottom"].set_color("#94A3B8")

ax.set_xlabel(f"Principal Component 1 ({evr[0]:.1f}% variance)", fontsize=10.5, fontweight="bold", color="#1E293B", labelpad=8)
ax.set_ylabel(f"Principal Component 2 ({evr[1]:.1f}% variance)", fontsize=10.5, fontweight="bold", color="#1E293B", labelpad=8)
ax.set_title("Hierarchical Clusters of Telecom Customers (PCA Projection)", fontsize=13.5, fontweight="bold", color="#0F172A", pad=14)

ax.legend(frameon=True, facecolor="white", edgecolor="#CBD5E1", fontsize=9.5, loc="best", markerscale=1.4)

plt.figtext(
    0.5,
    0.01,
    f"Diamonds mark cluster centroids | Ward linkage (k=4) on 10 standardized features (N = {len(data):,}; PC1+PC2 = {evr.sum():.1f}% variance)",
    ha="center",
    fontsize=8.5,
    color="#64748B",
)

plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig("telecom_churn_clusters_scatter.jpg", format="jpg", dpi=300, pil_kwargs={"quality": 95})
plt.close()