"""Reproducible modeling functions for the cleaned capstone analysis."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

RANDOM_STATE = 42
TARGET = "status"
EXPECTED_ROWS = 148_670
EXPECTED_COLUMNS = 34
EXPECTED_MD5 = "83219ca562954e0f74eb8c9a48a81559"

EXCLUDED_FEATURES = {
    "id": "record identifier",
    "year": "constant in the supplied data",
    "rate_of_interest": "missing for 99.45% of defaults and 0% of non-defaults",
    "interest_rate_spread": "missing for 100% of defaults and 0% of non-defaults",
    "upfront_charges": "missing for 99.58% of defaults",
    "property_value": "large target-linked missingness gap",
    "ltv": "same target-linked availability pattern as property value",
    "dtir1": "large target-linked missingness gap",
}


@dataclass
class ModelResult:
    name: str
    pipeline: Pipeline
    predictions: np.ndarray
    probabilities: np.ndarray
    metrics: dict[str, float]
    confusion: np.ndarray


def file_md5(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_dataset(path: str | Path, verify_checksum: bool = True) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {path}. See data/README.md for placement instructions."
        )
    if verify_checksum and file_md5(path) != EXPECTED_MD5:
        raise ValueError("Dataset checksum does not match the reviewed capstone file.")

    frame = pd.read_csv(path)
    frame.columns = frame.columns.str.strip().str.lower()
    if frame.shape != (EXPECTED_ROWS, EXPECTED_COLUMNS):
        raise ValueError(
            f"Expected {(EXPECTED_ROWS, EXPECTED_COLUMNS)}, received {frame.shape}."
        )
    if set(frame[TARGET].dropna().unique()) != {0, 1}:
        raise ValueError("Status must be binary with values 0 and 1.")
    return frame


def missingness_by_target(frame: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for column in frame.columns:
        if column == TARGET or not frame[column].isna().any():
            continue
        rates = frame.groupby(TARGET)[column].apply(lambda values: values.isna().mean())
        class_0 = float(rates.get(0, 0.0))
        class_1 = float(rates.get(1, 0.0))
        rows.append(
            {
                "feature": column,
                "missing_rate_status_0": class_0,
                "missing_rate_status_1": class_1,
                "absolute_gap": abs(class_1 - class_0),
            }
        )
    return pd.DataFrame(rows).sort_values("absolute_gap", ascending=False).reset_index(drop=True)


def prepare_features(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    to_drop = [TARGET, *EXCLUDED_FEATURES]
    features = frame.drop(columns=to_drop)
    target = frame[TARGET].astype(int)
    return features, target


def build_preprocessor(features: pd.DataFrame) -> ColumnTransformer:
    categorical = features.select_dtypes(include=["object", "category"]).columns.tolist()
    numeric = features.select_dtypes(exclude=["object", "category"]).columns.tolist()

    numeric_pipeline = make_pipeline(
        SimpleImputer(strategy="median", add_indicator=True),
        StandardScaler(),
    )
    categorical_pipeline = make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore"),
    )
    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, numeric),
            ("categorical", categorical_pipeline, categorical),
        ]
    )


def candidate_models() -> dict[str, Any]:
    return {
        "Logistic Regression": LogisticRegression(
            max_iter=1500,
            random_state=RANDOM_STATE,
        ),
        "Decision Tree": DecisionTreeClassifier(
            max_depth=12,
            min_samples_leaf=20,
            random_state=RANDOM_STATE,
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=200,
            min_samples_leaf=3,
            n_jobs=-1,
            random_state=RANDOM_STATE,
        ),
    }


def train_and_evaluate(
    frame: pd.DataFrame,
) -> tuple[pd.DataFrame, dict[str, ModelResult], pd.DataFrame, pd.Series]:
    features, target = prepare_features(frame)
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.20,
        stratify=target,
        random_state=RANDOM_STATE,
    )

    results: dict[str, ModelResult] = {}
    for name, model in candidate_models().items():
        pipeline = Pipeline(
            steps=[
                ("preprocess", build_preprocessor(x_train)),
                ("smote", SMOTE(random_state=RANDOM_STATE)),
                ("model", model),
            ]
        )
        pipeline.fit(x_train, y_train)
        probabilities = pipeline.predict_proba(x_test)[:, 1]
        predictions = (probabilities >= 0.50).astype(int)
        metrics = {
            "accuracy": accuracy_score(y_test, predictions),
            "precision": precision_score(y_test, predictions, zero_division=0),
            "recall": recall_score(y_test, predictions, zero_division=0),
            "f1": f1_score(y_test, predictions, zero_division=0),
            "roc_auc": roc_auc_score(y_test, probabilities),
            "pr_auc": average_precision_score(y_test, probabilities),
        }
        results[name] = ModelResult(
            name=name,
            pipeline=pipeline,
            predictions=predictions,
            probabilities=probabilities,
            metrics=metrics,
            confusion=confusion_matrix(y_test, predictions),
        )

    metrics_frame = pd.DataFrame(
        [{"model": result.name, **result.metrics} for result in results.values()]
    ).sort_values("roc_auc", ascending=False)
    return metrics_frame.reset_index(drop=True), results, x_test, y_test


def metadata(frame: pd.DataFrame, dataset_path: Path) -> dict[str, Any]:
    return {
        "dataset": "data/raw/Loan_Default.csv",
        "dataset_md5": file_md5(dataset_path),
        "rows": int(frame.shape[0]),
        "columns": int(frame.shape[1]),
        "target": TARGET,
        "positive_class": 1,
        "class_counts": {str(k): int(v) for k, v in frame[TARGET].value_counts().sort_index().items()},
        "random_state": RANDOM_STATE,
        "excluded_features": EXCLUDED_FEATURES,
    }


def write_metadata(payload: dict[str, Any], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
