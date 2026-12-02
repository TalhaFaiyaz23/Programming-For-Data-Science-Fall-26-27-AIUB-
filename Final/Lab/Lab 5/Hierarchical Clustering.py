# Hierarchical clustering on telecom_churn.csv 
from pathlib import Path

import pandas as pd
from sklearn.cluster import AgglomerativeClustering
from sklearn.preprocessing import StandardScaler


DATA_FILE = Path(__file__).with_name("telecom_churn.csv")
N_CLUSTERS = 4


def main():
	data = pd.read_csv(DATA_FILE)
	if data.empty:
		raise ValueError("telecom_churn.csv contains no data rows.")

	# Keep identifiers and the churn target for output, but exclude them from clustering.
	id_column = next(
		(c for c in data.columns if c.strip().lower() in {"customerid", "customer_id"}),
		None,
	)
	churn_column = next((c for c in data.columns if c.strip().lower() == "churn"), None)
	identifiers = data[id_column].copy() if id_column else pd.Series(data.index, name="Row")
	churn = data[churn_column].copy() if churn_column else None
	features = data.drop(columns=[c for c in (id_column, churn_column) if c is not None])

	# Convert numeric values stored as text (such as TotalCharges) where possible.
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

	encoded = pd.concat([numeric, pd.get_dummies(categorical, dtype=float)], axis=1)
	encoded = encoded.loc[:, encoded.nunique(dropna=False) > 1]
	if encoded.empty:
		raise ValueError("No usable feature columns were found.")

	scaled = StandardScaler().fit_transform(encoded)
	cluster_count = min(N_CLUSTERS, len(data))
	clusters = AgglomerativeClustering(
		n_clusters=cluster_count, linkage="ward"
	).fit_predict(scaled)

	results = pd.DataFrame({"CustomerID": identifiers, "Cluster": clusters})
	if churn is not None:
		results["Churn"] = churn.to_numpy()
	output_file = DATA_FILE.with_name("telecom_churn_clusters.csv")
	results.to_csv(output_file, index=False)

	print(f"Created {cluster_count} clusters for {len(data)} records.")
	print("Cluster sizes:\n", results["Cluster"].value_counts().sort_index())
	if churn is not None:
		print("\nChurn proportions by cluster (for interpretation):")
		print(pd.crosstab(results["Cluster"], results["Churn"], normalize="index").round(3))
	print(f"\nAssignments saved to {output_file}")


if __name__ == "__main__":
	main()
