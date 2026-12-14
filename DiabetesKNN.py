"""KNN classification on diabetes.csv with all metrics required by the lab manual.
Place diabetes.csv beside this file.
Required packages: pandas, scikit-learn.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score, confusion_matrix, classification_report,
    precision_score, recall_score
)


def main():
    data = pd.read_csv("diabetes.csv")
    if "Outcome" not in data.columns:
        print("The dataset must contain an 'Outcome' target column.")
        return

    print("First five rows of dataset:")
    print(data.head())

    X = data.drop(columns=["Outcome"]).copy()
    y = data["Outcome"].copy()

    # In this dataset, zero is not a realistic measurement for these columns;
    # treat it as missing. Do not calculate replacement medians from test data.
    zero_columns = [
        "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"
    ]
    missing_columns = [column for column in zero_columns if column not in X.columns]
    if missing_columns:
        print("Required diabetes columns are missing:", missing_columns)
        return

    X = X.apply(pd.to_numeric, errors="coerce")
    X[zero_columns] = X[zero_columns].replace(0, np.nan)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Use training-set medians to fill both training and testing data.
    training_medians = X_train.median(numeric_only=True)
    X_train = X_train.fillna(training_medians)
    X_test = X_test.fillna(training_medians)

    # KNN depends on distance, so scale every feature using training data only.
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    knn = KNeighborsClassifier(n_neighbors=5)
    knn.fit(X_train_scaled, y_train)
    predictions = knn.predict(X_test_scaled)

    accuracy = accuracy_score(y_test, predictions)
    error_rate = 1 - accuracy
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))
    print(f"\nAccuracy  : {accuracy:.4f} ({accuracy * 100:.2f}%)")
    print(f"Error rate: {error_rate:.4f} ({error_rate * 100:.2f}%)")
    print(f"Precision : {precision:.4f}")
    print(f"Recall    : {recall:.4f}")
    print("\nClassification Report:")
    print(classification_report(
        y_test, predictions,
        labels=[0, 1],
        target_names=["Non-Diabetic", "Diabetic"],
        zero_division=0
    ))


if __name__ == "__main__":
    main()
