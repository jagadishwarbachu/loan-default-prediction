from pathlib import Path

from src.loan_default.modeling import (
    EXPECTED_COLUMNS,
    EXPECTED_ROWS,
    EXCLUDED_FEATURES,
    load_dataset,
    prepare_features,
)

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "data" / "raw" / "Loan_Default.csv"


def test_reviewed_dataset_contract():
    frame = load_dataset(DATASET)
    assert frame.shape == (EXPECTED_ROWS, EXPECTED_COLUMNS)
    assert set(frame["status"].unique()) == {0, 1}
    assert not frame["id"].duplicated().any()


def test_clean_feature_policy():
    frame = load_dataset(DATASET)
    features, target = prepare_features(frame)
    assert "status" not in features.columns
    assert not set(EXCLUDED_FEATURES).intersection(features.columns)
    assert target.mean() > 0.20
    assert target.mean() < 0.30
