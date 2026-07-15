# Customer Churn Analysis — Telecom Industry

Data Analyst internship project predicting customer churn for a telecom provider, using SQL for aggregation and Python for machine learning.

## Objective

Predict which customers are likely to churn, identify the strongest drivers of churn, and translate the findings into actionable retention strategies.

## Dataset

[Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) — 7,043 customers, 21 features (demographics, account info, subscribed services, and churn label). Raw file: `Telco-Customer-Churn.csv`.

## Key Findings

| Insight | Detail |
|---|---|
| Contract type is the #1 churn driver | 42.7% churn (month-to-month) vs. 2.8% (two-year contracts) |
| New customers are highest risk | 52.9% churn in months 0-6, dropping to 9.5% at 49+ months |
| Payment method matters | Electronic check payers churn at 45.3% — ~3x automatic payment methods |
| Top predictive features | Total Charges, Monthly Charges, Tenure, Contract Type |

## Model Performance

Random Forest Classifier (80/20 train-test split, class-balanced):

- **Accuracy:** 79%
- **ROC-AUC:** 0.82
- **Churn Precision / Recall:** 64% / 47%

Every customer was scored with a churn probability and segmented into three tiers for retention targeting:

| Segment | Customers | Avg. Churn Probability |
|---|---|---|
| At Risk | 1,823 (26%) | 0.91 |
| Dormant | 851 (12%) | 0.41 |
| Loyal | 4,369 (62%) | 0.09 |

## Tech Stack

- **MySQL** — data storage and aggregation queries
- **Python** — Pandas, Scikit-learn, Matplotlib, Seaborn, SHAP
- **PowerPoint / Word** — stakeholder-facing report and deck

## Repository Structure

This repo is currently flat (no subfolders) — file names below match what's in the project as-is:

```
├── Telco-Customer-Churn.csv          # raw dataset
├── schema.sql                        # database + table creation (DDL)
├── database                          # Python script: creates MySQL DB/table via pymysql
├── Load_DAta.py                      # loads the cleaned CSV into MySQL
├── Churn_queries.sql                 # aggregation queries (churn rate by segment)
├── Fetch_and_model.py                # pulls data from MySQL, trains model, segments customers
├── telecom_churn_analysis.ipynb      # full EDA + modeling walkthrough
├── churn_predictions_segmented.csv   # every customer scored + segmented (output)
├── churn_report.pptx                 # stakeholder presentation
├── project_report.docx               # full project report (Word)
└── README.md
```

> **Suggested cleanup:** for a cleaner repo, consider organizing into `data/`, `sql/`, `scripts/`, `notebooks/`, `outputs/`, and `reports/` folders, and renaming files to consistent `snake_case` (e.g. `database` → `scripts/create_db.py`, `Load_DAta.py` → `scripts/load_data.py`, `Fetch_and_model.py` → `scripts/fetch_and_model.py`, `Churn_queries.sql` → `sql/churn_queries.sql`).

## How to Run

1. Install dependencies:
   ```bash
   pip install pandas sqlalchemy pymysql scikit-learn matplotlib seaborn shap
   ```

2. Set your MySQL password as an environment variable instead of hardcoding it (see Note below):
   ```bash
   export DB_PASSWORD="your_mysql_password"       # Mac/Linux
   $env:DB_PASSWORD = "your_mysql_password"        # Windows PowerShell
   ```

3. Create the database and table:
   ```bash
   python database
   ```
   (This script creates the `telecom_churn` database and `customers` table — equivalent to running `schema.sql` directly.)

4. Load the data:
   ```bash
   python Load_DAta.py
   ```

5. Run the queries in `Churn_queries.sql` via MySQL Workbench or CLI for the aggregation insights.

6. Train the model and generate segmented predictions:
   ```bash
   python Fetch_and_model.py
   ```

   Or open `telecom_churn_analysis.ipynb` for the full walkthrough with visualizations and SHAP-based explainability.

## Recommendations

1. **Target month-to-month customers** with incentives to move to longer contract terms
2. **Strengthen onboarding** in the first 6 months, where churn risk is highest
3. **Reduce electronic check friction** by promoting autopay adoption
4. **Bundle security & support services** for at-risk segments, since customers without these churn more

## Note on Security

`database`, `Load_DAta.py`, and `Fetch_and_model.py` currently hardcode the MySQL password (`DB_PASSWORD = "Harsh"`) directly in the script. Before sharing or committing this repo publicly, replace this with an environment variable (e.g. `os.environ["DB_PASSWORD"]`) and add a `.env`/config file to `.gitignore`.
