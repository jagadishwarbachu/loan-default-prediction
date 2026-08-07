# Capstone project summary

## Objective

Build and compare classification models that estimate loan-default risk from financial, demographic, and loan-application data.

## Academic context

This was a four-person Master's capstone project at DePaul University's School of Computing. Jagadishwar Bachu's recorded contribution was implementing SMOTE and handling model tuning. Full team attribution appears in the repository README and `CITATION.cff`.

## Original project outcome

The original notebook explored Logistic Regression, Decision Tree, Naive Bayes, Random Forest, and XGBoost. After removing three obviously leakage-affected fields, it reported XGBoost ROC-AUC of approximately 0.893 and Random Forest ROC-AUC of approximately 0.881.

Those historical values are not treated as the final portfolio benchmark because other fields still contain substantial target-linked missingness and preprocessing was learned before the split.

## Verified portfolio re-analysis

The cleaned version excludes six target-linked fields, performs all learned preprocessing inside the training pipeline, and applies SMOTE only to training data.

Random Forest produces the strongest ROC-AUC and PR-AUC of the three verified cleaned models. Logistic Regression produces higher default recall at the standard threshold. The trade-off demonstrates why lending models require threshold selection based on error costs rather than accuracy alone.

## Key lesson

The most valuable result of this capstone is not the original near-perfect score. It is the discovery that feature availability and missing-data patterns can leak the outcome. Correcting that problem creates a more honest model and a stronger demonstration of practical data-science judgment.

## Limitations

- Exact upstream data provenance and redistribution license are incomplete.
- All records are from one year.
- No temporal or out-of-source validation is available.
- No formal probability calibration or fairness audit has been completed.
- The work is educational and must not be used for lending decisions.
