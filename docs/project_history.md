# Project history and scope

## Original academic project

This work was completed as a four-person capstone project in a Master's degree program at DePaul University's School of Computing. The supplied proposal defined the goal as predicting loan default from financial, demographic, and loan attributes.

The proposal established the following research questions:

1. Which features are most predictive of loan default?
2. Can risky applications be identified accurately?
3. How are credit score and income associated with default?
4. How do loan purpose, region, and security type relate to default likelihood?

The intended methods included exploratory analysis, missing-data handling, feature engineering, class-imbalance treatment, and comparison of at least three classifiers.

## Team attribution

The final academic report records these contributions:

- Lakshmi Chandra Srujan Tandra: data cleaning and feature engineering
- Jagadishwar Bachu: SMOTE implementation and model tuning
- Venkat Kirit Reddy Mereddy: exploratory visualizations and report compilation
- Tharun Kumar Reddy Male: model evaluation, discussion, and editing

## Portfolio reconstruction

The original notebook is an iterative record with duplicated preprocessing, mutable train/test objects, out-of-order execution, deprecated calls, and preliminary leakage-affected results. This portfolio edition does not erase that history. It keeps unmodified originals in a private, Git-ignored archive and adds a separate reproducible analysis.

Earlier referenced project conversations discussed Student Performance analysis and Social Network Analysis. Those were unrelated projects and are intentionally excluded from this repository.

## Corrections made in this edition

- Standardized the target as `1 = default`, `0 = no default`, following the proposal and notebook.
- Removed target-linked operational fields from the cleaned feature set.
- Moved imputation and encoding inside a training pipeline.
- Applied SMOTE only to training data.
- Replaced invalid tuning parameters.
- Reported PR-AUC in addition to accuracy and ROC-AUC.
- Distinguished original historical results from the verified cleaned re-analysis.
- Preserved all four team members' credit and Jagadishwar Bachu's specific contribution.
