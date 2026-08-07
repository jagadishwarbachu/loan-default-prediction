# Cleaned methodology

## Prediction point

The cleaned analysis is framed as an application-time screening exercise. A feature must be plausibly available before or at the lending decision and must not reveal the outcome through its availability pattern.

## Target

`Status = 1` is treated as default and `Status = 0` as no default. Class 1 represents approximately 24.64% of the supplied records.

## Feature policy

The following fields are excluded:

| Field | Reason |
|---|---|
| `id` | Record identifier |
| `year` | Constant in the supplied data |
| `rate_of_interest` | Missing for 99.45% of defaults and 0% of non-defaults |
| `interest_rate_spread` | Missing for 100% of defaults and 0% of non-defaults |
| `upfront_charges` | Missing for 99.58% of defaults |
| `property_value` | Large target-linked missingness gap |
| `ltv` | Same target-linked availability pattern as property value |
| `dtir1` | Large target-linked missingness gap |

This is deliberately conservative. A future version may reintroduce a field only after confirming when it is created and validating it in a time-based sample.

## Split and preprocessing

1. Perform an 80/20 stratified split with random seed 42.
2. Learn numeric median imputations from the training fold only.
3. Learn categorical modes and one-hot categories from the training fold only.
4. Standardize numeric fields where required.
5. Apply SMOTE only after preprocessing and only to training data.
6. Fit each model on the resampled training representation.
7. Evaluate once on the untouched test set.

## Models

- Logistic Regression: interpretable baseline
- Decision Tree: rule-based nonlinear baseline with depth/leaf constraints
- Random Forest: ensemble model with stronger ranking performance

The original notebook also evaluated Naive Bayes and XGBoost. They are preserved in the historical materials but are not required for the cleaned baseline comparison.

## Metrics

- Accuracy: overall classification rate
- Precision: proportion of predicted defaults that are actual defaults
- Recall: proportion of actual defaults detected
- F1: balance between default precision and recall
- ROC-AUC: ranking quality across thresholds
- PR-AUC: ranking quality focused on the minority default class

The 0.50 threshold is reported for comparability, not as a production recommendation. A lender must choose a threshold using validated business costs and regulatory constraints.
