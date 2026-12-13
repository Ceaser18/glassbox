from pathlib import Path

import joblib
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from apps.credit.data import load_credit_data

PROTECTED = ["personal_status", "age", "foreign_worker"]


def build_pipeline(numeric_cols, categorical_cols):
    preprocess = ColumnTransformer(
        [
            ("num", StandardScaler(), numeric_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
        ]
    )
    return Pipeline(
        [
            ("preprocess", preprocess),
            ("model", LogisticRegression(max_iter=1000)),
        ]
    )


def main():
    df = load_credit_data()
    X = df.drop(columns=["is_bad"] + PROTECTED)
    y = df["is_bad"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    numeric_cols = X.select_dtypes(include="number").columns.tolist()
    categorical_cols = X.select_dtypes(exclude="number").columns.tolist()

    pipe = build_pipeline(numeric_cols, categorical_cols)
    pipe.fit(X_train, y_train)

    probs = pipe.predict_proba(X_test)[:, 1]
    print("Test AUC:", round(roc_auc_score(y_test, probs), 3))

    Path("models").mkdir(exist_ok=True)
    joblib.dump(pipe, "models/credit_lr.joblib")


if __name__ == "__main__":
    main()
