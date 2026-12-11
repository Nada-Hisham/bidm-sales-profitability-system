# 📊 Global Superstore — Sales & Profitability Intelligence System

An end-to-end **Business Intelligence & Data Mining (BIDM)** solution developed for **4th-Year Management Information Systems (MIS), Alexandria University**.

🔗 **[Launch Live Interactive Dashboard (Streamlit)](https://bidm-superstore-dashboard.streamlit.app/)**

---

## 📌 Executive Summary & Key Findings

* **Total Sales:** $12,642,905.00 | **Total Profit:** $1,467,457.29 | **Profit Margin:** 11.61%
* **Orders & Volume:** 51,290 order lines (25,035 distinct orders) | 178,312 units sold | **Avg. Discount:** 14.29%
* **Core Insight:** Heavy discounting (particularly above 20%) is strongly associated with reduced profitability, especially in the *Furniture (Tables)* sub-category. This pattern is supported by OLAP analysis and Random Forest feature importance.

---

## 📁 Repository Structure & Deliverables

| Component | Files | Description |
| :--- | :--- | :--- |
| **Star Schema Warehouse** | `Fact_Sales.csv`, `Dim_*.csv` | 1 Fact table + 4 Dimension tables (`Customer`, `Product`, `Location`, `Date`) |
| **ETL & Data Quality** | `etl.py`, `check.py` | Data cleaning, surrogate key generation, and referential integrity validation |
| **OLAP & SQL Analytics** | `olap.py`, `olap_queries.sql`, `run_sql.py` | Multi-dimensional Roll-up, Drill-down, Slice, Dice, and Pivot queries (ROLAP) |
| **EDA & Data Mining** | `stage4_EDA.py`, `stage5_datamining.py`, `*.png` | Visual & statistical EDA, K-Means Customer Segmentation, and Random Forest Classification |
| **Interactive Dashboards** | `app.py`, `Sales_Performance_Dashboard.pbix` | Live Python Streamlit web app & single-page Power BI executive report |
| **Documentation Report** | `BIDM_Final_Report_GlobalSuperstore.pdf` | Comprehensive 7-stage project documentation, methodology, and business recommendations |
