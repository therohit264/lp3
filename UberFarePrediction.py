"""Uber fare prediction using Linear Regression and Random Forest Regression.

Place the Kaggle file named 'uber.csv' in the same folder as this program.
Required packages: pandas, numpy, matplotlib, seaborn, scikit-learn.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error


DATA_FILE = "uber.csv"
REQUIRED_COLUMNS = [
    "fare_amount", "pickup_datetime", "pickup_longitude", "pickup_latitude",
    "dropoff_longitude", "dropoff_latitude", "passenger_count"
]


def calculate_distance(lat1, lon1, lat2, lon2):
    """Return great-circle distance in kilometres using the Haversine formula."""
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = (
        np.sin(dlat / 2) ** 2
        + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    )
    a = np.clip(a, 0, 1)  # protects sqrt from tiny floating-point rounding errors
    return 6371.0 * 2 * np.arcsin(np.sqrt(a))


def evaluate_model(name, actual, predicted):
    r2 = r2_score(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    mae = mean_absolute_error(actual, predicted)
    print(f"\n{name}")
    print(f"R2 Score : {r2:.4f}")
    print(f"RMSE     : {rmse:.4f}")
    print(f"MAE      : {mae:.4f}")
    return {"Model": name, "R2 Score": r2, "RMSE": rmse, "MAE": mae}


def main():
    try:
        df = pd.read_csv(DATA_FILE)
    except FileNotFoundError:
        print(f"Cannot find {DATA_FILE}. Place the Kaggle dataset in this folder.")
        return

    missing_columns = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing_columns:
        print("The dataset is missing these required columns:", missing_columns)
        return

    # Remove columns that do not help predict the fare.
    df.drop(columns=["Unnamed: 0", "key"], errors="ignore", inplace=True)

    # Convert numeric columns safely; invalid text values become missing values.
    numeric_columns = [
        "fare_amount", "pickup_longitude", "pickup_latitude",
        "dropoff_longitude", "dropoff_latitude", "passenger_count"
    ]
    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Convert date and time into a format from which we can extract useful values.
    df["pickup_datetime"] = pd.to_datetime(
        df["pickup_datetime"], errors="coerce", utc=True
    )
    df.dropna(subset=REQUIRED_COLUMNS, inplace=True)

    df["hour"] = df["pickup_datetime"].dt.hour
    df["day"] = df["pickup_datetime"].dt.day
    df["month"] = df["pickup_datetime"].dt.month
    df["year"] = df["pickup_datetime"].dt.year
    df["day_of_week"] = df["pickup_datetime"].dt.dayofweek
    df.drop(columns=["pickup_datetime"], inplace=True)

    # Remove clearly invalid fares, passenger counts and coordinates.
    df = df[df["fare_amount"] > 0]
    df = df[df["passenger_count"].between(1, 6)]
    df = df[
        df["pickup_longitude"].between(-75, -72)
        & df["dropoff_longitude"].between(-75, -72)
        & df["pickup_latitude"].between(40, 42)
        & df["dropoff_latitude"].between(40, 42)
    ].copy()

    if df.empty:
        print("No rows remain after data cleaning. Check the dataset and filters.")
        return

    # Calculate distance between pickup and drop-off points in kilometres.
    df["distance"] = calculate_distance(
        df["pickup_latitude"], df["pickup_longitude"],
        df["dropoff_latitude"], df["dropoff_longitude"]
    )
    df = df[df["distance"].between(0.1, 100)].copy()

    if len(df) < 10:
        print("Not enough valid rows remain for a reliable train/test split.")
        return

    print("First five cleaned rows:")
    print(df.head())
    print("\nDataset shape after preprocessing:", df.shape)

    # Show fare outliers before model training.
    plt.figure(figsize=(8, 4))
    sns.boxplot(x=df["fare_amount"])
    plt.title("Fare Amount Before Outlier Removal")
    plt.show()

    # Show correlations between numeric columns, including the target fare.
    correlation = df.corr(numeric_only=True)
    print("\nCorrelation with fare amount:")
    print(correlation["fare_amount"].sort_values(ascending=False))
    plt.figure(figsize=(10, 7))
    sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.show()

    # Split first. IQR limits are learned from training fares only to reduce leakage.
    X = df.drop(columns=["fare_amount"])
    y = df["fare_amount"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    q1 = y_train.quantile(0.25)
    q3 = y_train.quantile(0.75)
    iqr = q3 - q1
    lower_limit = max(0, q1 - 1.5 * iqr)
    upper_limit = q3 + 1.5 * iqr
    print(f"\nFare outlier limits from training data: {lower_limit:.2f} to {upper_limit:.2f}")

    train_keep = y_train.between(lower_limit, upper_limit)
    test_keep = y_test.between(lower_limit, upper_limit)
    removed_train = int((~train_keep).sum())
    removed_test = int((~test_keep).sum())
    X_train, y_train = X_train.loc[train_keep], y_train.loc[train_keep]
    X_test, y_test = X_test.loc[test_keep], y_test.loc[test_keep]
    print(f"Removed training outliers: {removed_train}")
    print(f"Removed testing outliers: {removed_test}")

    plt.figure(figsize=(8, 4))
    sns.boxplot(x=y_train)
    plt.title("Training Fares After Outlier Removal")
    plt.tight_layout()
    plt.show()

    if len(X_train) < 2 or len(X_test) < 2:
        print("Too few rows remain after outlier removal to evaluate the models.")
        return

    print("Training rows:", len(X_train))
    print("Testing rows:", len(X_test))

    # Model 1: Linear Regression.
    linear_model = LinearRegression()
    linear_model.fit(X_train, y_train)
    linear_predictions = linear_model.predict(X_test)

    # Model 2: Random Forest Regression.
    forest_model = RandomForestRegressor(
        n_estimators=100, max_depth=20, random_state=42, n_jobs=-1
    )
    forest_model.fit(X_train, y_train)
    forest_predictions = forest_model.predict(X_test)

    linear_scores = evaluate_model("Linear Regression", y_test, linear_predictions)
    forest_scores = evaluate_model("Random Forest Regression", y_test, forest_predictions)

    results = pd.DataFrame([linear_scores, forest_scores]).set_index("Model")
    print("\nModel Comparison:")
    print(results.round(4))

    # These metrics have different units/scales; the table is the main comparison.
    results[["R2 Score"]].plot(kind="bar", figsize=(7, 4), legend=False)
    plt.title("R2 Score Comparison")
    plt.ylabel("R2 Score (higher is better)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
