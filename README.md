# Thiranex Retail Analytics

### An End-to-End Retail Data Analytics Project

## 1. About the Project

Retail businesses generate large amounts of sales data every day. Understanding this data helps businesses identify customer behaviour, monitor sales performance, and make better business decisions.

This project focuses on analyzing retail transaction data using Python and presenting meaningful business insights through an interactive Streamlit dashboard.

The project was developed as part of the Thiranex Retail Analytics Internship Task.

## 2. Project Objectives

- Analyze overall retail sales and revenue.
- Identify top-performing products.
- Understand country-wise sales performance.
- Study customer purchasing behaviour.
- Perform customer segmentation using RFM analysis.
- Explore sales forecasting and prediction results.
- Build an interactive dashboard to visualize important insights.

## 3. Dataset Used

**Dataset:** Online Retail Dataset

**Source:** UCI Machine Learning Repository

https://archive.ics.uci.edu/dataset/352/online+retail

The dataset contains retail transaction information, including invoice numbers, product details, quantities, prices, customer IDs, and transaction dates.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Data exploration |

## 5. Project Structure

```text
Thiranex_Retail_Analytics/
│
├── app.py
│
├── data/
│   └── processed/
│       ├── customer_segments.csv
│       ├── daily_sales.csv
│       ├── sales_data.csv
│       └── sales_predictions.csv
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
└── .gitignore
```

## 6. Key Features

### Sales Analysis
Analyzes retail revenue, orders, and sales performance.

### Product Analysis
Identifies products contributing to retail sales.

### Country-wise Analysis
Explores sales distribution across different countries.

### Customer Segmentation
Uses RFM (Recency, Frequency, Monetary) analysis to understand different customer groups.

### Sales Prediction
Visualizes actual and predicted sales values to explore forecasting performance.

### Interactive Dashboard
Provides a visual interface for exploring important retail analytics results.

## 7. Dashboard

The Streamlit dashboard presents:

- Key performance indicators (KPIs).
- Revenue and order insights.
- Country-wise revenue charts.
- Top-performing products.
- Customer segmentation.
- Actual versus predicted sales.

## 8. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/deepi1094/Thiranex-Retail-Analytics.git
```

### Step 2: Open the Project Folder

```bash
cd Thiranex-Retail-Analytics
```

### Step 3: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit
```

### Step 4: Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

**Note:** The processed CSV files required by the dashboard are included in the repository. The original raw dataset is excluded from GitHub and can be downloaded from the UCI source above.

## 9. Author

**Deepika**

## 10. Acknowledgement

This project was developed as part of the Thiranex Retail Analytics Internship Task, using the publicly available UCI Online Retail dataset.
