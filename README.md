# 📊 Global Superstore — Sales & Profitability Intelligence System

An end-to-end **Business Intelligence & Data Mining (BIDM)** solution developed for **4th-Year Management Information Systems (MIS), Alexandria University**.

🔗 **[Launch Live Interactive Dashboard (Streamlit)](https://bidm-superstore-dashboard.streamlit.app/)**

---

### 📌 Executive Summary & Key Findings
* **Total Sales:** $12,642,501.91 | **Total Profit:** $1,467,457.29 | **Profit Margin:** 11.61%
* **Orders & Volume:** 51,290 transactions | 178,312 units sold | **Avg. Discount:** 14.29%
* **Core Insight:** Heavy discounting (>20%)—particularly in the *Furniture (Tables)* sub-category—is the primary driver of margin erosion, confirmed via both OLAP slicing and Random Forest feature importance.

---

### 🗂️ Repository Structure & Deliverables
| Component | Files | Description |
| :--- | :--- | :--- |
| **Star Schema Warehouse** | `Fact_Sales.csv`, `Dim_*.csv` | 1 Fact table + 4 Dimension tables (`Customer`, `Product`, `Location`, `Date`) |
| **ETL & Data Quality** | `etl.py`, `check.py` | Data cleaning, surrogate key generation, and referential integrity validation |
| **OLAP & SQL Analytics** | `olap.py`, `olap_queries.sql`, `run_sql.py` | Multi-dimensional Roll-up, Drill-down, Slice, Dice, and Pivot queries |
| **EDA & Data Mining** | `stage4_EDA.py`, `stage5_datamining.py`, `*.png` | Visual EDA, K-Means Customer Segmentation, and Random Forest Classification |
| **Interactive Dashboards** | `app.py`, `Sales_Performance_Dashboard.pbix` | Live Python Streamlit web app & 3-page Power BI executive report |
