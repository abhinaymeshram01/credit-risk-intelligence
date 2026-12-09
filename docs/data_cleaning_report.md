# Data Cleaning Report

## Dataset
Default of Credit Card Clients — UCI Repository

## Initial Validation
- Rows: 30,000
- Columns: 24
- Missing values: 0
- Exact duplicate rows: 35
- Infinite values: 0

## Validation Results
- No negative credit limits.
- No negative payment amounts.
- No invalid target values.
- All columns have integer data types.

## Cleaning Decisions
1. Retained all 30,000 records.
2. Retained 35 exact duplicate rows because customer identity could not be verified.
3. Preserved undocumented categorical codes for further investigation.
4. Retained negative bill amounts.
5. Retained zero payment amounts.
6. Retained extreme values rather than applying arbitrary outlier removal.
7. No missing-value imputation was required.

## Output
data/processed/credit_default_cleaned.csv

## Limitations
The original customer ID was not included in the downloaded feature dataframe.
Duplicate customer identities cannot be verified.
Some categorical codes require further investigation.