# Credit Risk Intelligence & Default Prediction System

An end-to-end machine learning application for credit risk analysis, customer default probability prediction, portfolio monitoring, and risk segmentation.

The project combines **XGBoost, probability calibration, SHAP explainability, PostgreSQL, FastAPI, and Streamlit** to build an interactive credit risk analytics system.

---

## Project Overview

Credit risk assessment helps financial institutions understand the likelihood of borrowers defaulting on their payments.

This project develops a machine learning-based system that:

- Predicts the probability of customer payment default.
- Categorizes customers into illustrative risk segments.
- Analyzes portfolio-level credit risk metrics.
- Identifies repayment behavior associated with default.
- Explains model predictions using SHAP.
- Provides REST API access through FastAPI.
- Stores and retrieves customer records using PostgreSQL.
- Visualizes portfolio analytics through an interactive Streamlit dashboard.

:::writing{variant="standard" id="73519"}
## Dashboard Preview

### 1. Portfolio Overview

![Portfolio Overview](docs/Screenshots/portfolio-overview.png)

### 2. Risk Segmentation

![Risk Segmentation](docs/Screenshots/risk-segmentation.png)

### 3. Customer Default Prediction

![Customer Prediction](docs/Screenshots/customer-prediction.png)

### 4. FastAPI Documentation

![FastAPI Swagger UI](docs/Screenshots/api-documentation.png)

---

## Key Features

### 1. Machine Learning-Based Default Prediction

- Implemented Logistic Regression, Random Forest, and XGBoost.
- Handled class imbalance using `scale_pos_weight`.
- Applied feature engineering to capture repayment behavior.
- Selected the XGBoost model based on validation performance.
- Evaluated classification performance using precision, recall, F1-score, ROC-AUC, and Average Precision.

### 2. Probability Calibration

Applied two calibration techniques:

- Sigmoid Calibration (Platt Scaling)
- Isotonic Regression

Compared calibration performance using:

- Brier Score
- Log Loss
- Reliability Diagrams

Sigmoid calibration achieved a Brier Score of **0.1318** and Log Loss of **0.4220** on a held-out calibration evaluation set of 2,400 observations.

### 3. Model Explainability

Integrated SHAP (SHapley Additive exPlanations) to understand model behavior.

Explainability analysis includes:

- SHAP Summary Plot
- SHAP Feature Importance
- SHAP Dependence Plots
- Individual Prediction Waterfall Plots

The analysis identified repayment delay frequency, repayment status, and bill utilization among the influential model features.

### 4. Portfolio Analytics

The dashboard provides:

- Total customer count
- Portfolio default rate
- Total credit limit
- Outstanding September statement balance
- Defaulted customer count
- Default rates by repayment delay
- Default rates by delay frequency
- Default rates by bill utilization segment

### 5. Customer Default Prediction

Users can enter customer financial and repayment information through the Streamlit interface.

The application returns:

- Calibrated default probability
- Illustrative risk category: Low, Moderate, or High

### 6. REST API

FastAPI exposes endpoints for:

- Application health checks
- Portfolio analytics
- Customer information retrieval
- Customer default probability prediction

Interactive API documentation is available through Swagger UI.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn, XGBoost |
| Model Explainability | SHAP |
| Probability Calibration | Scikit-learn |
| Backend | FastAPI |
| Data Validation | Pydantic |
| Database | PostgreSQL |
| ORM / Database Access | SQLAlchemy |
| Frontend | Streamlit |
| Dependency Management | uv |
| Model Persistence | Joblib, XGBoost JSON |

---

## Dataset

**Default of Credit Card Clients Dataset**

Source: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)

- Records: 30,000
- Explanatory variables: 23
- Target variable: Default payment next month
- Observation period: April–September 2005
- Currency: New Taiwan Dollars (NTD)

### Target Distribution

| Class | Description | Records | Percentage |
|---|---|---:|---:|
| 0 | No default | 23,364 | 77.88% |
| 1 | Default | 6,636 | 22.12% |

The dataset contains demographic information, credit limits, repayment statuses, bill statements, and payment amounts.

---

## Feature Engineering

Five additional features were created to capture customer repayment behavior and billing patterns.

| Feature | Description |
|---|---|
| `DELAY_MONTHS_COUNT` | Number of months with positive repayment delay status |
| `MAX_DELAY_MONTHS` | Maximum positive repayment delay status |
| `BILL_UTILIZATION_SEP` | September bill amount divided by credit limit |
| `BILL_TREND` | Difference between September and April bill amounts |
| `AVG_MONTHLY_BILL_CHANGE` | Average absolute change between consecutive monthly bill amounts |

These features were evaluated alongside the original dataset features during model experimentation.

---

## Model Performance

### XGBoost Classification Performance

The following results are from the original XGBoost model evaluated on the stratified 6,000-record test split, using a classification threshold of 0.60.

| Metric | Score |
|---|---:|
| Accuracy | 79.52% |
| Precision | 53.61% |
| Recall | 54.79% |
| F1 Score | 54.19% |
| ROC-AUC | 0.7788 |
| Average Precision | 0.5577 |

### Probability Calibration Results

A separate calibration experiment used a fresh XGBoost model trained on 19,200 observations, with 2,400 observations for calibration fitting and 2,400 held out for calibration evaluation.

| Model | Brier Score | Log Loss | ROC-AUC |
|---|---:|---:|---:|
| Uncalibrated XGBoost | 0.1744 | 0.5298 | 0.7940 |
| Sigmoid Calibration | **0.1318** | **0.4220** | **0.7940** |
| Isotonic Calibration | 0.1324 | 0.4320 | 0.7931 |

Sigmoid calibration achieved the lowest Brier Score and Log Loss among the evaluated approaches.

**Note:** The classification results and calibration results come from separate model experiments and evaluation splits. They should not be interpreted as metrics from one identical fitted model.

---

## Explainability Insights

SHAP analysis helped identify important patterns in model predictions.

Key observations:

- Repayment delay frequency was among the strongest model drivers.
- Recent repayment status had substantial influence.
- Bill utilization contributed to individual prediction outcomes.
- Feature interactions and nonlinear relationships were visible in dependence plots.

SHAP values describe model behavior, not causal relationships.

---

## System Architecture

```text
                  Customer / User
                         |
                         v
              Streamlit Dashboard
                         |
             HTTP Requests / Responses
                         |
                         v
                  FastAPI Backend
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
    Portfolio       Customer         Prediction
    Analytics       Retrieval        Pipeline
          |              |              |
          v              v              v
      PostgreSQL      PostgreSQL    Feature Engineering
                                       |
                                       v
                                  Preprocessor
                                       |
                                       v
                                    XGBoost
                                       |
                                       v
                               Sigmoid Calibration
                                       |
                                       v
                              Risk Classification
```

---

## Project Structure

```text
credit-risk-intelligence/
│
├── api/
│   ├── main.py
│   └── schemas.py
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│
├── models/
│   ├── credit_risk_preprocessor.pkl
│   ├── credit_risk_xgboost.json
│   └── credit_risk_sigmoid_calibrator.pkl
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_model_experimentation.ipynb
│
├── scripts/
│   └── setup_database.py
│
├── sql/
│   └── schema.sql
│
├── src/
│   ├── analysis/
│   │   ├── portfolio.py
│   │   └── stress_testing.py
│   │
│   ├── data/
│   │   └── ingestion.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   ├── customer_repository.py
│   │   ├── analytics_repository.py
│   │   ├── database_service.py
│   │   ├── schema_manager.py
│   │   └── health.py
│   │
│   ├── features/
│   │   └── engineering.py
│   │
│   └── models/
│       └── predict.py
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.13
- PostgreSQL
- uv package manager
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/abhinaymeshram01/credit-risk-intelligence.git

cd credit-risk-intelligence
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root.

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/credit_risk_db
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

Never commit your actual `.env` file.

### 4. Prepare the Dataset

Download the Default of Credit Card Clients dataset from the UCI repository and place the processed CSV at:

```text
data/processed/credit_default_cleaned.csv
```

The application expects the cleaned dataset with the column names used by the project.

### 5. Create Database Tables and Load Data

First, create the PostgreSQL database named `credit_risk_db`.

Then execute:

```bash
uv run python scripts/setup_database.py
```

### 6. Start FastAPI

```bash
uv run uvicorn api.main:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start Streamlit

Open a second terminal:

```bash
uv run streamlit run dashboard/app.py
```

Dashboard:

```text
http://localhost:8501
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Application and database health |
| GET | `/portfolio/summary` | Portfolio summary metrics |
| GET | `/portfolio/default-rate-by-delay` | Default rate by repayment status |
| GET | `/portfolio/default-rate-by-delay-count` | Default rate by delay frequency |
| GET | `/portfolio/default-rate-by-utilization` | Default rate by utilization segment |
| GET | `/customers/{customer_id}` | Retrieve customer information |
| POST | `/predict` | Predict customer default probability |

Interactive documentation: `http://127.0.0.1:8000/docs`

---

## Important Limitations and Assumptions

This project is an educational and portfolio-oriented prototype, not a production credit underwriting system.

1. **Historical dataset:** The data represents credit card customers observed in 2005. Its patterns may not generalize to current credit portfolios.
2. **Validation:** Model evaluation uses stratified random splits, not out-of-time validation.
3. **Risk categories:** The 0.30 and 0.60 probability boundaries are illustrative thresholds, not approved banking risk policies.
4. **Calibration:** Calibration results are based on a separate held-out calibration evaluation set. Further independent validation is required.
5. **Exposure calculations:** Statement balances are not equivalent to regulatory Exposure at Default (EAD), and portfolio summaries should not be interpreted as regulatory capital or expected credit loss calculations.
6. **Fairness and governance:** Demographic variables require additional fairness, legal, and governance assessment before any real-world lending application.
7. **Stress scenarios:** The stress-testing module provides simplified hypothetical sensitivity analysis, not validated regulatory stress testing.

---

## Future Improvements

- Docker and Docker Compose deployment.
- Cloud deployment using AWS.
- CI/CD with GitHub Actions.
- Model monitoring and prediction drift detection.
- Out-of-time model validation.
- Fairness and bias evaluation.
- Automated model evaluation and experiment tracking.
- Improved database logging and audit trails.
- More comprehensive API and integration tests.

---

## Author

**Abhinay Meshram**

B.Sc. Information Technology | Machine Learning & Generative AI

- GitHub: [@abhinaymeshram01](https://github.com/abhinaymeshram01)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/abhinaymeshram01)