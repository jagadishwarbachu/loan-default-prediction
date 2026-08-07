# Data dictionary

The meanings below are reconstructed from column names, observed categories, the proposal, and the original report. They are not an authoritative vendor schema.

| Column | Type | Working interpretation |
|---|---|---|
| `ID` | integer | Sequential record identifier |
| `year` | integer | Observation year; always 2019 in supplied file |
| `loan_limit` | category | Conforming/non-conforming loan indicator |
| `Gender` | category | Applicant gender category, including joint/not available |
| `approv_in_adv` | category | Pre-approval indicator |
| `loan_type` | category | Encoded loan product type |
| `loan_purpose` | category | Encoded loan purpose |
| `Credit_Worthiness` | category | Encoded credit-worthiness class |
| `open_credit` | category | Open-credit indicator |
| `business_or_commercial` | category | Business/commercial-purpose indicator |
| `loan_amount` | integer | Requested or originated loan amount |
| `rate_of_interest` | numeric | Interest rate; excluded from cleaned model |
| `Interest_rate_spread` | numeric | Spread over a benchmark; excluded |
| `Upfront_charges` | numeric | Upfront fees or charges; excluded |
| `term` | numeric | Loan term in months |
| `Neg_ammortization` | category | Negative-amortization indicator |
| `interest_only` | category | Interest-only feature indicator |
| `lump_sum_payment` | category | Lump-sum/balloon-payment indicator |
| `property_value` | numeric | Property valuation; excluded from cleaned model |
| `construction_type` | category | Site-built/manufactured-home indicator |
| `occupancy_type` | category | Primary/investment/secondary-residence indicator |
| `Secured_by` | category | Security/collateral type |
| `total_units` | category | Number of property units |
| `income` | numeric | Applicant income; unit/frequency undocumented |
| `credit_type` | category | Credit-bureau source |
| `Credit_Score` | integer | Credit score, observed range 500–900 |
| `co-applicant_credit_type` | category | Co-applicant credit-bureau source |
| `age` | category | Applicant age band |
| `submission_of_application` | category | Submission channel/type |
| `LTV` | numeric | Loan-to-value ratio; excluded from cleaned model |
| `Region` | category | Geographic region |
| `Security_Type` | category | Direct/indirect security type |
| `Status` | binary | Target: 1 = default, 0 = no default |
| `dtir1` | numeric | Debt-to-income ratio; excluded from cleaned model |
