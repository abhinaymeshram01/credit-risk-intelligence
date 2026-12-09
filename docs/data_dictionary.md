# Credit Default Dataset — Data Dictionary

## Dataset Information
- Source: UCI Machine Learning Repository
- Dataset ID: 350
- Records: 30,000
- Predictors: 23
- Target: DEFAULT
- Currency: New Taiwan Dollars (NTD)
- Observation period: April–September 2005

## Target
- DEFAULT = 0: No default payment next month
- DEFAULT = 1: Default payment next month

## Feature Groups
1. Credit and demographic information
2. Repayment status history
3. Monthly bill statement amounts
4. Previous payment amounts

## Data Quality Notes
- Missing values: 0
- Infinite values: 0
- Exact duplicate rows: 35
- Conflicting duplicate feature groups: 21
- Additional undocumented categorical codes exist.
- Extreme values are retained for baseline modelling.
- Customer identity cannot be verified without ID.

## Important Limitations
- Historical dataset from Taiwan, 2005.
- Not a modern loan-underwriting dataset.
- Statistical associations do not establish causation.
- Results should not be interpreted as validated production credit-risk decisions.

## Citation
Yeh, I. (2009). Default of Credit Card Clients.
UCI Machine Learning Repository.
https://doi.org/10.24432/C55S3H