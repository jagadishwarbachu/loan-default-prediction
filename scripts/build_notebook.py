"""Build the concise portfolio notebook from version-controlled cell sources."""

from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "notebooks" / "loan_default_prediction.ipynb"

nb = nbf.v4.new_notebook()
nb["metadata"] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.13"},
}
nb["cells"] = [
    nbf.v4.new_markdown_cell(
        """# Loan Default Prediction — cleaned portfolio analysis

This notebook reconstructs a four-person DePaul University Master's capstone project. It keeps the original research objective while correcting target-definition, leakage, and reproducibility problems identified during repository review.

**Target:** `Status = 1` means default; `Status = 0` means no default.<br>
**Individual contribution:** Jagadishwar Bachu implemented SMOTE and handled model tuning in the original team project."""
    ),
    nbf.v4.new_code_cell(
        """from pathlib import Path
import sys
import pandas as pd

ROOT = Path.cwd()
if not (ROOT / 'src').exists():
    ROOT = Path.cwd().parent
sys.path.insert(0, str(ROOT))

from src.loan_default.modeling import (
    EXCLUDED_FEATURES,
    load_dataset,
    missingness_by_target,
    train_and_evaluate,
)
from src.loan_default.run_analysis import main as run_analysis

DATASET = ROOT / 'data' / 'raw' / 'Loan_Default.csv'"""
    ),
    nbf.v4.new_markdown_cell("## 1. Load and validate the reviewed dataset"),
    nbf.v4.new_code_cell(
        """df = load_dataset(DATASET)
overview = pd.DataFrame({
    'value': [df.shape[0], df.shape[1], df['status'].eq(0).sum(), df['status'].eq(1).sum(), df.duplicated().sum()],
}, index=['rows', 'columns', 'no_default_count', 'default_count', 'duplicate_rows'])
overview"""
    ),
    nbf.v4.new_markdown_cell(
        """## 2. Audit leakage through feature availability

The original models reached almost perfect performance. The audit below shows why: several fields are almost always missing for defaults and present for non-defaults. A model can infer the answer from field availability rather than transferable credit-risk relationships."""
    ),
    nbf.v4.new_code_cell("missingness_by_target(df).head(10).round(4)"),
    nbf.v4.new_markdown_cell("## 3. Apply the conservative feature policy"),
    nbf.v4.new_code_cell(
        "pd.DataFrame({'feature': EXCLUDED_FEATURES.keys(), 'reason': EXCLUDED_FEATURES.values()})"
    ),
    nbf.v4.new_markdown_cell(
        """## 4. Train and evaluate

All learned preprocessing is inside the pipeline. Numeric medians, categorical modes, and one-hot categories are learned from training data. SMOTE is applied only after the split and only inside the training path. The test set remains untouched."""
    ),
    nbf.v4.new_code_cell(
        """metrics, model_results, X_test, y_test = train_and_evaluate(df)
metrics.round(4)"""
    ),
    nbf.v4.new_code_cell(
        """# Regenerate the versioned CSV, metadata, and figures.
run_analysis(ROOT)"""
    ),
    nbf.v4.new_markdown_cell(
        """## 5. Interpretation

- Random Forest provides the strongest ROC-AUC and PR-AUC in this conservative comparison.
- Logistic Regression detects more defaults at the default 0.50 threshold.
- The lower cleaned scores are more credible than the original perfect-score experiments.
- A production decision would require cost-based threshold selection, temporal validation, probability calibration, fairness testing, and governance review.

This notebook demonstrates an academic modeling workflow. It must not be used to make lending decisions."""
    ),
]

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
nbf.write(nb, OUTPUT)
print(OUTPUT)
