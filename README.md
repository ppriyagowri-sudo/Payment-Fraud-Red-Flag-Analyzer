# 🛡️ PayGuard – Payment Fraud Red-Flag Analyzer

## Project Overview
PayGuard is an interactive dashboard that identifies potentially suspicious payment transactions using rule-based risk scoring.

## Technologies Used
- Python
- Streamlit
- Pandas
- Plotly

## Key Features
- Transaction risk scoring
- High-risk transaction alerts
- Interactive visualizations
- Transaction and customer search
- Risk-level and amount filters
- Downloadable CSV reports

## Project Results

| Metric | Count |
|--------|------:|
| Total Transactions | 1,000 |
| High Risk | 106 |
| Medium Risk | 424 |
| Low Risk | 470 |
| High-Risk Rate | 10.60% |

## Project Files
- `app.py` – Interactive dashboard
- `generate_data.py` – Synthetic dataset generation
- `fraud_detection.py` – Risk scoring logic
- `eda.py` – Exploratory data analysis
- `payment_transactions.csv` – Original dataset
- `analyzed_transactions.csv` – Scored dataset

## How to Run

Install dependencies:

`pip install streamlit pandas plotly`

Run the dashboard:

`streamlit run app.py`

## Disclaimer
This project uses synthetic data and rule-based risk scoring for educational purposes. Risk flags do not confirm actual fraud.


## Dashboard Screenshots

### Risk Distribution
![Risk Distribution](Risk%20Distribution.png)

### Transactions by Payment Method
![Transactions by Payment Method](Transaction%20By%20Payment%20Method.png)

### Risk Level Comparison
![Risk Level Comparison](Risk%20Level%20Comparision.png)

### Daily Transaction Trends
![Daily Transaction Trends](Daily%20Transaction%20Trends.png)

