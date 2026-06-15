# 🛍️ Retail / Customer Analytics Dashboard

An end-to-end customer analytics project analyzing purchasing behavior, repeat customer patterns, revenue trends, and customer segmentation using **SQL, Python, and Power BI**.

![Status](https://img.shields.io/badge/status-completed-brightgreen)
![Tech](https://img.shields.io/badge/tech-PowerBI%20%7C%20SQL%20%7C%20Python%20%7C%20Streamlit-blue)

---

## 📌 Project Overview

This project simulates a 2-year transaction history for 1,000 customers (6,000+ transactions) and builds a complete analytics pipeline to understand **customer behavior and revenue growth**.

1. **Data Generation** — Realistic synthetic transaction dataset (Python/Pandas)
2. **SQL Analysis** — 15 queries covering revenue trends, segmentation, repeat purchases
3. **EDA & Visualization** — Python (Pandas, Matplotlib, Seaborn)
4. **Interactive Dashboards** — Power BI + bonus Streamlit web app

---

## 🎯 Business Questions Answered

- How is monthly revenue growing over time?
- What % of customers are repeat buyers vs one-time?
- How do customers segment by purchase frequency (VIP/Frequent/Occasional/One-Time)?
- Which product categories generate the most revenue?
- Online vs In-Store — which channel performs better?
- Which cities contribute most to revenue?
- Does loyalty membership impact spending?
- Who are the top customers by lifetime value?

---

## 📁 Project Structure

```
retail-customer-analytics/
├── data/
│   ├── customers.csv         # 1,000 customer records
│   ├── transactions.csv      # 6,141 transaction records
│   └── retail.db              # SQLite database
├── sql/
│   └── analysis_queries.sql   # 15 SQL analysis queries
├── python/
│   ├── generate_data.py       # Dataset generation script
│   ├── eda_analysis.py         # EDA & chart generation
│   └── *.png                  # Generated visualizations
├── powerbi/
│   └── POWERBI_GUIDE.md        # Step-by-step dashboard build guide (DAX)
├── streamlit_app/              # Bonus: Live interactive web dashboard
│   ├── app.py
│   ├── requirements.txt
│   └── DEPLOY_GUIDE.md
├── screenshots/                # Power BI dashboard screenshots
└── README.md
```

---

## 🔍 Key Insights

| Metric | Value |
|---|---|
| Total Revenue | ₹5.58 Crore |
| Total Transactions | 6,141 |
| Unique Customers | 1,000 |
| Avg Order Value | ₹9,088 |
| Repeat Customer Rate | 71.0% |
| Top Revenue Category | Electronics (₹3.72 Cr) |
| Top Channel | Online (₹3.07 Cr) |
| Top Customer Segment | Frequent Buyers (₹2.27 Cr) |
| Top City by Revenue | Mumbai (₹91.4 Lakh) |

---

## 📈 Visualizations

| Monthly Revenue Growth | Repeat vs One-Time Customers |
|---|---|
| ![Monthly](python/01_monthly_revenue_growth.png) | ![Repeat](python/02_repeat_vs_onetime.png) |

| Revenue by Category | Channel Performance |
|---|---|
| ![Category](python/03_category_revenue.png) | ![Channel](python/04_channel_performance.png) |

| Customer Segments | Revenue by City |
|---|---|
| ![Segments](python/05_customer_segments.png) | ![City](python/06_city_revenue.png) |

---

## 🛠️ Tech Stack

- **Power BI** — Interactive dashboard, DAX measures, drill-through
- **Streamlit + Plotly** — Bonus live web dashboard with filters
- **SQL (SQLite)** — Data analysis queries, joins, segmentation
- **Python** — Pandas, NumPy, Matplotlib, Seaborn for EDA

---

## 🚀 How to Run

```bash
# 1. Generate the dataset
cd python
python generate_data.py

# 2. Run EDA and generate charts
python eda_analysis.py

# 3. Load CSVs into Power BI Desktop
# Follow powerbi/POWERBI_GUIDE.md for dashboard build steps

# 4. (Bonus) Run live web dashboard
cd ../streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Dashboard Pages (Power BI)

1. **Executive Summary** — KPIs, revenue trend, repeat customer donut, category revenue
2. **Customer Segmentation** — VIP/Frequent/Occasional/One-Time, top customers, age groups
3. **Channel & Geography** — Online vs In-Store, city-wise revenue, payment methods
4. **Growth & Trends** — New vs returning customers, discount impact, MoM growth

*(See `powerbi/POWERBI_GUIDE.md` for full DAX measures and build steps)*

---

## 💡 Business Recommendations (from analysis)

- **Double down on Online channel** — generates 55% of total revenue with growing trend.
- **Retention programs for Occasional buyers** — converting them to Frequent could significantly boost revenue (Frequent segment already contributes ~40% of revenue with fewer customers).
- **Expand loyalty program** — members likely show higher average order values.
- **Electronics category** drives highest revenue — ensure inventory and marketing focus here.

---

## 👤 Author

**Mohammad Sheran Asgar**
B.Tech CSE, Noida Institute of Engineering and Technology (NIET)

---

## 📄 Resume Bullet Points

- Analyzed customer purchasing behavior across **6,000+ transactions and 1,000 customers** using SQL and Power BI to identify revenue trends and segmentation.
- Built dashboards to monitor business KPIs including repeat customer rate (71%), average order value, and monthly revenue growth.
- Segmented customers into VIP/Frequent/Occasional/One-Time tiers using SQL, identifying retention opportunities to improve revenue.
- Built an interactive Streamlit web dashboard with live filters for customer and revenue analysis, deployable for free hosting.
