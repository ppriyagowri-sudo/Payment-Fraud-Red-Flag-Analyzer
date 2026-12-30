import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="PayGuard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ PayGuard")
st.subheader("Payment Fraud Red-Flag Analyzer")

# CSV file upload
st.sidebar.header("Transaction Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload a transaction CSV",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("File uploaded successfully!")
else:
    df = pd.read_csv("analyzed_transactions.csv")

# Validate required columns
required_columns = {
    "transaction_id",
    "customer_id",
    "amount",
    "risk_level",
    "risk_score",
    "failed_attempts",
    "timestamp",
    "payment_method"
}

if not required_columns.issubset(df.columns):
    st.error("Please upload an analyzed transaction CSV.")
    st.stop()

# Risk level filter
risk_filter = st.sidebar.selectbox(
    "Select Risk Level",
    ["All", "High", "Medium", "Low"]
)

if risk_filter != "All":
    df = df[df["risk_level"] == risk_filter]

# Transaction amount filter
min_amount = st.sidebar.slider(
    "Minimum Transaction Amount",
    min_value=0,
    max_value=100000,
    value=0,
    step=1000
)

df = df[df["amount"] >= min_amount]

# Red-flag explanations
def explain_risk(row):
    reasons = []

    if row["amount"] > 80000:
        reasons.append("High transaction amount")
    elif row["amount"] > 50000:
        reasons.append("Moderately high amount")

    if row["failed_attempts"] >= 4:
        reasons.append("Multiple failed attempts")

    if pd.to_datetime(row["timestamp"]).hour < 5:
        reasons.append("Late-night transaction")

    return ", ".join(reasons) if reasons else "No red flags"


df = df.copy()
df["red_flag_reason"] = df.apply(explain_risk, axis=1)

# KPI calculations
total = len(df)
high_risk = (df["risk_level"] == "High").sum()
medium_risk = (df["risk_level"] == "Medium").sum()
low_risk = (df["risk_level"] == "Low").sum()

# High-risk alert
if high_risk > 0:
    st.warning(
        f"Attention: {high_risk} high-risk transactions detected."
    )
else:
    st.success("No high-risk transactions in the current selection.")

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", total)
col2.metric("High Risk", high_risk)
col3.metric("Medium Risk", medium_risk)
col4.metric("Low Risk", low_risk)

# High-risk transaction rate
risk_rate = (high_risk / total * 100) if total > 0 else 0

st.metric(
    "High-Risk Transaction Rate",
    f"{risk_rate:.2f}%"
)

st.divider()

# Dashboard charts
if not df.empty:

    # Risk distribution chart
    st.subheader("Risk Distribution")

    risk_counts = df["risk_level"].value_counts().reset_index()
    risk_counts.columns = ["Risk Level", "Count"]

    fig = px.pie(
        risk_counts,
        names="Risk Level",
        values="Count",
        hole=0.4,
        color="Risk Level",
        color_discrete_map={
            "High": "red",
            "Medium": "orange",
            "Low": "green"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    # Payment method distribution
    st.subheader("Transactions by Payment Method")

    payment_counts = (
        df["payment_method"]
        .value_counts()
        .reset_index()
    )

    payment_counts.columns = ["Payment Method", "Count"]

    bar_fig = px.bar(
        payment_counts,
        x="Payment Method",
        y="Count",
        color="Payment Method"
    )

    st.plotly_chart(bar_fig, use_container_width=True)

    # Risk level comparison
    st.subheader("Risk Level Comparison")

    comparison = (
        df.groupby("risk_level")
        .size()
        .reset_index(name="Transactions")
    )

    comparison_fig = px.bar(
        comparison,
        x="risk_level",
        y="Transactions",
        color="risk_level",
        color_discrete_map={
            "High": "red",
            "Medium": "orange",
            "Low": "green"
        },
        text="Transactions"
    )

    st.plotly_chart(
        comparison_fig,
        use_container_width=True
    )

    # Daily transaction trends
    st.subheader("Daily Transaction Trends")

    trend_df = df.copy()

    trend_df["date"] = pd.to_datetime(
        trend_df["timestamp"]
    ).dt.date

    daily_trends = (
        trend_df.groupby("date")
        .size()
        .reset_index(name="Transactions")
    )

    line_fig = px.line(
        daily_trends,
        x="date",
        y="Transactions",
        markers=True,
        title="Daily Payment Activity"
    )

    st.plotly_chart(line_fig, use_container_width=True)

else:
    st.warning("No transactions match the selected filters.")

# Transaction search
st.subheader("Search Transactions")

search = st.text_input(
    "Enter Transaction ID or Customer ID",
    key="transaction_search"
).strip()

filtered_df = df.copy()

if search:
    filtered_df = df[
        df["transaction_id"].astype(str).str.contains(
            search, case=False, na=False, regex=False
        )
        |
        df["customer_id"].astype(str).str.contains(
            search, case=False, na=False, regex=False
        )
    ]

    if filtered_df.empty:
        st.info("No matching transactions found.")
    else:
        st.success(f"{len(filtered_df)} matching transactions found.")

# Transaction table
st.subheader("Filtered Transactions")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# Download report
st.download_button(
    label="Download Analysis Report",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="payguard_report.csv",
    mime="text/csv"
)