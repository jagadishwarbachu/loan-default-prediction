# Loan Default Prediction

A reproducible reconstruction of a four-person Master's capstone project completed at DePaul University's School of Computing. The project studies whether demographic, financial, and loan-application attributes can help identify higher-risk applications while controlling for class imbalance and data leakage.

## Project status

This repository is a cleaned portfolio edition of the original academic work. It preserves the original research questions and team attribution while rebuilding the modeling workflow so that preprocessing is learned from training data only.

The cleaned analysis uses `Status = 1` for default and `Status = 0` for no default, matching the original proposal and notebook. It deliberately excludes fields whose availability is almost perfectly tied to the target.

## Team and contribution

The original capstone was completed by:

- Lakshmi Chandra Srujan Tandra — data cleaning and feature engineering
- Jagadishwar Bachu — SMOTE implementation and model tuning
- Venkat Kirit Reddy Mereddy — exploratory visualizations and report compilation
- Tharun Kumar Reddy Male — model evaluation, discussion, and editing

This portfolio repository must continue to be represented as team work. Jagadishwar Bachu's individual contribution was SMOTE implementation and model tuning.

## Dataset

The supplied file contains 148,670 rows and 34 columns. The original academic materials say it was downloaded from Kaggle, but they do not preserve the exact Kaggle URL or redistribution license.

For that reason, the raw CSV is excluded from Git. Place it at:

```text
data/raw/Loan_Default.csv
```

Expected checksum:

```text
MD5 83219ca562954e0f74eb8c9a48a81559
```

An identical checksum is archived at [Zenodo](https://doi.org/10.5281/zenodo.17833064), whose description says the file was originally published on Kaggle. See [data/README.md](data/README.md) for provenance and target details.

## Leakage policy

The following fields are excluded from the cleaned model because their missingness is strongly associated with `Status`, making them unreliable for an application-time prediction system:

```text
rate_of_interest
interest_rate_spread
upfront_charges
property_value
ltv
dtir1
```

`id` and the constant `year` field are also excluded. This conservative policy produces lower but more credible performance than the original perfect-score experiments.

## Verified cleaned results

All models use an 80/20 stratified split, training-only preprocessing, and SMOTE inside the training pipeline. Metrics below use the untouched test set and a 0.50 decision threshold.

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.835 | 0.675 | 0.636 | 0.655 | 0.837 | 0.764 |
| Decision Tree | 0.855 | 0.759 | 0.604 | 0.673 | 0.840 | 0.760 |
| Random Forest | 0.862 | 0.807 | 0.576 | 0.672 | 0.851 | 0.777 |

Random Forest has the strongest ranking performance, while Logistic Regression catches more defaults at the default threshold. A real lender would select a threshold using the relative cost of missed defaults and false alerts, not accuracy alone.

## Repository layout

```text
├── README.md
├── requirements.txt
├── CITATION.cff
├── data/
│   ├── README.md
│   └── raw/                     # Local only; ignored by Git
├── docs/
│   ├── data_dictionary.md
│   ├── methodology.md
│   └── project_history.md
├── figures/                     # Generated, verified plots
├── notebooks/
│   └── loan_default_prediction.ipynb
├── reports/
│   └── capstone_project_summary.md
├── results/
│   ├── model_metrics.csv
│   └── run_metadata.json
├── src/loan_default/
│   ├── modeling.py
│   └── run_analysis.py
└── tests/
    └── test_data_contract.py
```

The private archive contains unmodified copies of the supplied academic materials. It is ignored by Git because the report contains team members' university email addresses and publication permission has not been confirmed.

## Reproduce the analysis

Create a Python environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Place the CSV at `data/raw/Loan_Default.csv`, then run:

```bash
python -m src.loan_default.run_analysis
```

Or open and run `notebooks/loan_default_prediction.ipynb` from the repository root.

Run the data-contract tests with:

```bash
pytest
```

## Responsible-use limitations

- This is an academic portfolio project, not a production underwriting system.
- Dataset origin, collection procedure, and redistribution rights are incompletely documented.
- The data covers a single year and may not represent current lending populations.
- No causal conclusions should be drawn from feature associations.
- Demographic variables require a formal fairness and legal review before operational use.
- A lender would need temporal validation, probability calibration, threshold/cost analysis, explainability, monitoring, and governance controls.

## License

No open-source license is granted yet. The team should jointly select a code license and confirm permission before publishing original group artifacts or the dataset.
