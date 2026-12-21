# Customer Churn Analysis

An end-to-end customer churn analysis project using Python, Pandas and Power BI to explore customer behaviour, identify churn patterns, and derive actionable business insights through data analysis and interactive visualisation.

## Project Overview

Customer churn is an important business metric because losing customers can directly affect recurring revenue and long-term growth.

This project analyses customer, subscription and support data to understand churn behaviour, identify patterns across customer segments, and highlight factors associated with customer attrition.

## Tools & Technologies

- **Python** – Data processing and analysis
- **Pandas** – Data cleaning, transformation and feature engineering
- **NumPy** – Numerical operations
- **Power BI** – Interactive dashboard and visualisation
- **SQLite** – Source database used by the Python data-loading pipeline

## Project Workflow

1. **Data Loading:** Load the source data into Python.
2. **Data Cleaning:** Handle missing values, duplicates and support records; combine customer, subscription and support information.
3. **Feature Engineering:** Create a churn flag, complaint counts, escalation indicators and churn-risk categories.
4. **Exploratory Analysis:** Calculate churn and retention metrics, revenue indicators, and segment-level patterns.
5. **Dashboard Development:** Build an interactive Power BI dashboard to communicate the findings.

## Key Findings

The sample dataset contains 21 customers, including 6 churned customers and 15 retained customers.

- Overall churn rate: **28.57%**
- Overall retention rate: **71.43%**
- Highest churn rate by plan: **Basic – 60%**
- Highest churn rate by acquisition source: **Referral – 83.33%**
- Escalated customers: **4**, all of whom churned in this sample.
- Monthly revenue associated with churned customers: **73.94** (currency not specified in the source data).

These are exploratory findings from a small sample. They should not be interpreted as proof of causation or as representative of a wider customer population.

## Power BI Dashboard

![Customer Churn Dashboard](PowerBI/dashboard_preview.png)

The dashboard includes:
- Total customers
- Churn rate and retention rate
- Monthly revenue lost
- Churn analysis by plan
- Churn analysis by acquisition source and state
- Customer churn patterns by escalation status
- Interactive slicers for customer segmentation

## Repository Structure

```text
Customer-Churn-Analysis/
│
├── modules/
│   ├── load.py
│   ├── cleaning.py
│   ├── feature_eng.py
│   └── analysis.py
│
├── PowerBI/
│   ├── Customer_Churn_Dashboard.pbix
│   └── dashboard_preview.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

1. Clone or download this repository.
2. Install the Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Ensure the source database is available at the path expected by the data-loading module.
4. Run the Python modules in the appropriate workflow order.
5. Open the `.pbix` file in Microsoft Power BI Desktop to explore the dashboard.

## Limitations

- The analysis uses a small sample of 21 customers.
- Findings are descriptive and exploratory, not statistically generalisable.
- Churn-risk categories are based on the existing `churn_score` field and predefined thresholds; no predictive machine-learning model was trained.
- Revenue figures are presented without a currency designation because the source currency was not confirmed.

## Author
**Rudra**

IIT Jodhpur | BS in AI & Data Science

Interested in Data Science, Machine Learning, Analytics and Business Intelligence.

A portfolio project focused on practical data analysis, data preparation and business intelligence.
