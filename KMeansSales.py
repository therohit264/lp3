"""K-Means clustering on sales_data_sample.csv using the Elbow Method.
Place sales_data_sample.csv beside this file.
Required packages: pandas, matplotlib, seaborn, scikit-learn.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


FEATURE_COLUMNS = ["QUANTITYORDERED", "PRICEEACH", "SALES"]


def main():
    try:
        data = pd.read_csv("sales_data_sample.csv", encoding="unicode_escape")
    except FileNotFoundError:
        print("Cannot find sales_data_sample.csv. Place the dataset in this folder.")
        return

    missing_columns = [column for column in FEATURE_COLUMNS if column not in data.columns]
    if missing_columns:
        print("The dataset is missing these required columns:", missing_columns)
        return

    print("First five rows:")
    print(data.head())

    X = data[FEATURE_COLUMNS].apply(pd.to_numeric, errors="coerce")
    medians = X.median()
    X = X.fillna(medians)

    if len(X) < 2:
        print("At least two valid records are required for clustering.")
        return

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Calculate WCSS for K values 1 through 10 (or up to the row count).
    max_k = min(10, len(X))
    wcss = []
    k_values = range(1, max_k + 1)
    for k in k_values:
        model = KMeans(n_clusters=k, random_state=42, n_init=10)
        model.fit(X_scaled)
        wcss.append(model.inertia_)

    plt.plot(list(k_values), wcss, marker="o")
    plt.title("Elbow Method")
    plt.xlabel("Number of Clusters (K)")
    plt.ylabel("WCSS")
    plt.xticks(list(k_values))
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # The best K is chosen by locating the elbow in the displayed graph.
    while True:
        try:
            optimal_k = int(input(f"Enter the K selected from the elbow graph (1-{max_k}): "))
            if 1 <= optimal_k <= max_k:
                break
            print(f"Enter a value between 1 and {max_k}.")
        except ValueError:
            print("Please enter a whole number.")

    final_model = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
    data["Cluster"] = final_model.fit_predict(X_scaled)

    print("\nCluster Assignments:")
    print(data[FEATURE_COLUMNS + ["Cluster"]].head(10))
    print("\nNumber of records in each cluster:")
    print(data["Cluster"].value_counts().sort_index())

    plt.figure(figsize=(8, 5))
    sns.scatterplot(
        x=data["QUANTITYORDERED"], y=data["SALES"],
        hue=data["Cluster"], palette="viridis"
    )
    plt.title(f"K-Means Clustering of Sales Data (K={optimal_k})")
    plt.xlabel("Quantity Ordered")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
