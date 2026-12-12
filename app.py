
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Global Retail Analytics",
    page_icon="📊",
    layout="wide"
)

# ==================================================
# 2. HEADER
# ==================================================

st.title("Global Retail Analytics Dashboard")

st.caption(
    "Thiranex Internship — Task 4 | "
    "Retail Analysis | Customer Segmentation | Sales Prediction"
)

st.divider()

# ==================================================
# 3. DATA LOADING
# ==================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"

@st.cache_data
def load_data():

    sales_path = DATA_DIR / "sales_data.csv"
    rfm_path = DATA_DIR / "customer_segments.csv"
    prediction_path = DATA_DIR / "sales_predictions.csv"

    required_files = [
        sales_path,
        rfm_path,
        prediction_path
    ]

    missing_files = [
        str(file.name)
        for file in required_files
        if not file.exists()
    ]

    if missing_files:
        raise FileNotFoundError(
            "Missing processed files: " + ", ".join(missing_files)
        )

    sales = pd.read_csv(sales_path)
    rfm = pd.read_csv(rfm_path)
    predictions = pd.read_csv(prediction_path)

    return sales, rfm, predictions

try:
    sales, rfm, predictions = load_data()

except Exception as error:
    st.error(f"Data loading failed: {error}")
    st.info(
        "Check that all three CSV files exist in "
        "data/processed/."
    )
    st.stop()

# ==================================================
# 4. DATA VALIDATION AND PREPARATION
# ==================================================

required_sales_columns = [
    "Country",
    "InvoiceNo",
    "CustomerID",
    "StockCode",
    "Description",
    "Quantity",
    "UnitPrice"
]

missing_columns = [
    column for column in required_sales_columns
    if column not in sales.columns
]

if missing_columns:
    st.error(
        f"Missing columns in sales_data.csv: {missing_columns}"
    )
    st.stop()

if "InvoiceDate" not in sales.columns:
    st.error("InvoiceDate column is missing from sales_data.csv.")
    st.stop()

sales["InvoiceDate"] = pd.to_datetime(
    sales["InvoiceDate"],
    errors="coerce"
)

sales["Quantity"] = pd.to_numeric(
    sales["Quantity"],
    errors="coerce"
)

sales["UnitPrice"] = pd.to_numeric(
    sales["UnitPrice"],
    errors="coerce"
)

if "Revenue" not in sales.columns:
    sales["Revenue"] = sales["Quantity"] * sales["UnitPrice"]

sales["Revenue"] = pd.to_numeric(
    sales["Revenue"],
    errors="coerce"
)

sales["InvoiceNo"] = sales["InvoiceNo"].astype(str)

# Keep valid positive purchase records.
sales = sales.dropna(
    subset=["InvoiceDate", "Country", "Revenue"]
)

sales = sales[
    (sales["Quantity"] > 0) &
    (sales["UnitPrice"] > 0) &
    (~sales["InvoiceNo"].str.startswith("C"))
].copy()

if sales.empty:
    st.error("No valid purchase records were found.")
    st.stop()

# ==================================================
# 5. SIDEBAR FILTERS
# ==================================================

st.sidebar.title("Dashboard Filters")

countries = sorted(
    sales["Country"].dropna().unique().tolist()
)

selected_countries = st.sidebar.multiselect(
    "Select Countries",
    options=countries,
    default=countries
)

if not selected_countries:
    st.warning("Please select at least one country.")
    st.stop()

filtered = sales[
    sales["Country"].isin(selected_countries)
].copy()

if filtered.empty:
    st.warning("No records found for the selected countries.")
    st.stop()

# ==================================================
# 6. BUSINESS KPI CALCULATIONS
# ==================================================

total_revenue = filtered["Revenue"].sum()

total_orders = filtered["InvoiceNo"].nunique()

total_customers = filtered["CustomerID"].nunique()

total_products = filtered["StockCode"].nunique()

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)

total_units = filtered["Quantity"].sum()

# ==================================================
# 7. BUSINESS OVERVIEW
# ==================================================

st.header("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"£{total_revenue:,.2f}"
)

col2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "Unique Customers",
    f"{total_customers:,}"
)

col4.metric(
    "Average Order Value",
    f"£{average_order_value:,.2f}"
)

col5, col6 = st.columns(2)

col5.metric("Products Sold", f"{total_products:,}")
col6.metric("Units Sold", f"{total_units:,.0f}")

st.divider()

# ==================================================
# 8. DAILY REVENUE TREND
# ==================================================

st.header("Sales Performance")

st.subheader("Daily Revenue Trend")

daily_sales = (
    filtered.groupby(
        filtered["InvoiceDate"].dt.date
    )["Revenue"]
    .sum()
    .reset_index()
)

daily_sales.columns = ["Date", "Revenue"]

fig_daily = px.line(
    daily_sales,
    x="Date",
    y="Revenue",
    title="Daily Retail Revenue",
    markers=True,
    template="plotly_dark"
)

fig_daily.update_layout(
    xaxis_title="Date",
    yaxis_title="Revenue (£)",
    hovermode="x unified"
)

st.plotly_chart(
    fig_daily,
    use_container_width=True
)

# ==================================================
# 9. COUNTRY-WISE REVENUE
# ==================================================

st.subheader("Top 10 Countries by Revenue")

country_sales = (
    filtered.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_country = px.bar(
    country_sales,
    x="Revenue",
    y="Country",
    orientation="h",
    title="Revenue by Country",
    text_auto=".2s",
    template="plotly_dark"
)

fig_country.update_layout(
    xaxis_title="Revenue (£)",
    yaxis_title="Country",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(
    fig_country,
    use_container_width=True
)

st.divider()

# ==================================================
# 10. PRODUCT PERFORMANCE
# ==================================================

st.header("Product Performance")

top_products = (
    filtered.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_products = px.bar(
    top_products,
    x="Quantity",
    y="Description",
    orientation="h",
    title="Top 10 Best-Selling Products",
    template="plotly_dark"
)

fig_products.update_layout(
    xaxis_title="Units Sold",
    yaxis_title="Product",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(
    fig_products,
    use_container_width=True
)

st.divider()

# ==================================================
# 11. CUSTOMER SEGMENTATION
# ==================================================

st.header("Customer Analytics")

st.subheader("RFM Customer Segmentation")

segment_column = next(
    (
        column for column in [
            "Segment",
            "Customer_Segment",
            "segment",
            "Customer Segment"
        ]
        if column in rfm.columns
    ),
    None
)

if segment_column is not None:

    segment_counts = (
        rfm[segment_column]
        .fillna("Unknown")
        .value_counts()
        .rename_axis("Segment")
        .reset_index(name="Customers")
    )

    fig_segments = px.pie(
        segment_counts,
        names="Segment",
        values="Customers",
        title="Customer Distribution by Segment",
        hole=0.4,
        template="plotly_dark"
    )

    st.plotly_chart(
        fig_segments,
        use_container_width=True
    )

    st.subheader("Customer Segment Summary")

    st.dataframe(
        segment_counts,
        use_container_width=True,
        hide_index=True
    )

else:
    st.warning(
        "No recognised customer segment column was found "
        "in customer_segments.csv."
    )
    st.dataframe(rfm.head(10), use_container_width=True)

st.divider()

# ==================================================
# 12. SALES PREDICTION
# ==================================================

st.header("Sales Prediction")

st.subheader("Actual vs Predicted Sales")

required_prediction_columns = [
    "Actual Revenue",
    "Predicted Revenue"
]

missing_prediction_columns = [
    column for column in required_prediction_columns
    if column not in predictions.columns
]

if missing_prediction_columns:

    st.warning(
        "Missing prediction columns: "
        + ", ".join(missing_prediction_columns)
    )

else:

    date_column = next(
        (
            column for column in ["Date", "InvoiceDate"]
            if column in predictions.columns
        ),
        None
    )

    if date_column is None:
        predictions["Date"] = range(len(predictions))
        date_column = "Date"

    predictions["Actual Revenue"] = pd.to_numeric(
        predictions["Actual Revenue"],
        errors="coerce"
    )

    predictions["Predicted Revenue"] = pd.to_numeric(
        predictions["Predicted Revenue"],
        errors="coerce"
    )

    predictions = predictions.dropna(
        subset=[
            "Actual Revenue",
            "Predicted Revenue"
        ]
    )

    if not predictions.empty:

        fig_prediction = px.line(
            predictions,
            x=date_column,
            y=[
                "Actual Revenue",
                "Predicted Revenue"
            ],
            title="Actual vs Predicted Revenue",
            template="plotly_dark"
        )

        fig_prediction.update_layout(
            xaxis_title="Date",
            yaxis_title="Revenue (£)",
            hovermode="x unified"
        )

        st.plotly_chart(
            fig_prediction,
            use_container_width=True
        )

        # ==========================================
        # 13. MODEL EVALUATION WITHOUT SCIKIT-LEARN
        # ==========================================

        actual = predictions["Actual Revenue"].tolist()
        predicted = predictions["Predicted Revenue"].tolist()

        errors = [
            a - p
            for a, p in zip(actual, predicted)
        ]

        n = len(actual)

        mae = sum(
            abs(error) for error in errors
        ) / n

        mse = sum(
            error ** 2 for error in errors
        ) / n

        rmse = mse ** 0.5

        mean_actual = sum(actual) / n

        ss_res = sum(
            error ** 2 for error in errors
        )

        ss_tot = sum(
            (value - mean_actual) ** 2
            for value in actual
        )

        r2 = (
            1 - ss_res / ss_tot
            if ss_tot != 0 else 0
        )

        st.subheader("Prediction Model Evaluation")

        m1, m2, m3 = st.columns(3)

        m1.metric(
            "Mean Absolute Error",
            f"£{mae:,.2f}"
        )

        m2.metric(
            "Root Mean Squared Error",
            f"£{rmse:,.2f}"
        )

        m3.metric(
            "R² Score",
            f"{r2:.4f}"
        )

    else:
        st.warning("No valid prediction records are available.")

# ==================================================
# 14. PROJECT SUMMARY
# ==================================================

st.divider()

st.header("Project Summary")

st.write(
    "This project analyses online retail transactions to "
    "understand revenue performance, customer behaviour, "
    "product performance and sales predictions."
)

st.write(
    "The dashboard provides interactive country filters, "
    "business KPIs, revenue visualisations, RFM customer "
    "segmentation and prediction model evaluation."
)

st.success(
    "Global Retail Analytics Dashboard loaded successfully!"
)

st.caption(
    "Developed for Thiranex Internship — Task 4 | "
    "Python | Pandas | Plotly | Streamlit"
)