# Data Directory

This directory contains all datasets used in portfolio projects.

## Directory Structure

- `raw/` - Original, immutable source data
- `processed/` - Cleaned and transformed datasets
- `external/` - Third-party reference data

## Datasets

### Telco Customer Churn
- **Source:** [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- **License:** CC0 Public Domain
- **Description:** Telecom customer data with churn labels (7,043 records, 21 features)
- **Usage:** `notebooks/modeling/churn_prediction.ipynb`
- **Last Updated:** 2023-06-15

### Online Retail Dataset
- **Source:** [UCI ML Repository](https://archive.ics.uci.edu/ml/datasets/online+retail)
- **License:** Public
- **Description:** UK-based retail transaction data (541,909 transactions)
- **Usage:** `notebooks/exploratory/sales_analysis.ipynb`
- **Last Updated:** 2024-12-01

## Data Ethics & Privacy

All datasets in this portfolio are:
- Publicly available for research/educational purposes
- Properly attributed to original sources
- Free from personal identifiable information (PII)
- Used in compliance with respective licenses

## Adding New Datasets

1. Place raw data in `raw/` subdirectory
2. Document source, license, and description in this README
3. Keep processed versions in `processed/` with clear naming (e.g., `dataset_name_cleaned.csv`)
4. Never commit large files (>100MB) - use Git LFS or external hosting
