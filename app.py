import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Global Superstore - Interactive Dashboard",
    page_icon="📊",
    layout="wide",
)


def format_currency_compact(value: float) -> str:
    abs_val = abs(value)
    sign = "-" if value < 0 else ""
    if abs_val >= 1_000_000:
        return f"{sign}${abs_val / 1_000_000:.2f}M"
    if abs_val >= 1_000:
        return f"{sign}${abs_val / 1_000:.2f}K"
    return f"{sign}${abs_val:,.2f}"


def format_count_compact(value: int) -> str:
    if value >= 1_000_000:
        return f"{value / 1_000_000:.2f}M"
    if value >= 10_000:
        return f"{value / 1_000:.0f}K"
    if value >= 1_000:
        return f"{value / 1_000:.1f}K"
    return f"{value:,}"


def merge_dimension(fact_df: pd.DataFrame, dim_df: pd.DataFrame) -> pd.DataFrame:
    common_cols = [c for c in dim_df.columns if c in fact_df.columns]
    if not common_cols:
        return fact_df
    join_key = common_cols[0]
    cols_to_use = [join_key] + [c for c in dim_df.columns if c not in fact_df.columns]
    return fact_df.merge(dim_df[cols_to_use], on=join_key, how="left")


@st.cache_data
def load_star_schema() -> pd.DataFrame:
    fact_sales = pd.read_csv("Fact_Sales.csv")
    dim_customer = pd.read_csv("Dim_Customer.csv")
    dim_product = pd.read_csv("Dim_Product.csv")
    dim_location = pd.read_csv("Dim_Location.csv")
    dim_date = pd.read_csv("Dim_Date.csv")

    df = merge_dimension(fact_sales, dim_customer)
    df = merge_dimension(df, dim_product)
    df = merge_dimension(df, dim_location)
    df = merge_dimension(df, dim_date)

    date_col = next(
        (c for c in ["Full_Date", "Order.Date", "Date"] if c in df.columns),
        None,
    )
    if date_col:
        df["Parsed_Date"] = pd.to_datetime(df[date_col], errors="coerce")
        if "Year" not in df.columns:
            df["Year"] = df["Parsed_Date"].dt.year
    else:
        df["Parsed_Date"] = pd.NaT

    return df


try:
    df = load_star_schema()
except FileNotFoundError as e:
    st.error(
        f"Missing Star Schema CSV file: {e.filename}. "
        "Please place Fact_Sales.csv and all 4 Dim_*.csv files in the project folder."
    )
    st.stop()

st.title("📊 Global Superstore — Sales & Profitability Dashboard")
st.caption("Stage 6 — Interactive Python Dashboard (Star Schema Model: Streamlit + Plotly)")

# Sidebar Filters (English)
st.sidebar.header("Dashboard Filters")

years = sorted(df["Year"].dropna().unique().tolist())
selected_years = st.sidebar.multiselect("Year", years, default=years)

markets = sorted(df["Market"].dropna().unique().tolist())
selected_markets = st.sidebar.multiselect("Market", markets, default=markets)

categories = sorted(df["Category"].dropna().unique().tolist())
selected_categories = st.sidebar.multiselect("Category", categories, default=categories)

segments = sorted(df["Segment"].dropna().unique().tolist())
selected_segments = st.sidebar.multiselect("Customer Segment", segments, default=segments)

min_disc = float(df["Discount"].min())
max_disc = float(df["Discount"].max())
selected_discount = st.sidebar.slider(
    "Discount Range",
    min_value=min_disc,
    max_value=max_disc,
    value=(min_disc, max_disc),
)

filtered_df = df[
    df["Year"].isin(selected_years)
    & df["Market"].isin(selected_markets)
    & df["Category"].isin(selected_categories)
    & df["Segment"].isin(selected_segments)
    & df["Discount"].between(selected_discount[0], selected_discount[1])
]

if filtered_df.empty:
    st.warning("No records match the selected filter criteria.")
    st.stop()

# KPI Calculations (Ordered & Formatted to Match Power BI)
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
order_col = "Order.ID" if "Order.ID" in filtered_df.columns else "Order_ID"
total_orders = filtered_df[order_col].nunique()
profit_margin = (total_profit / total_sales * 100) if total_sales != 0 else 0.0
avg_discount =filtered_df["Discount"].mean() *100
kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
kpi1.metric("Total Sales", format_currency_compact(total_sales))
kpi2.metric("Total Profit", format_currency_compact(total_profit))
kpi3.metric("Total Orders", format_count_compact(total_orders))
kpi4.metric("Profit Margin", f"{profit_margin:.2f}%")
kpi5.metric("Average Discount", f"{avg_discount:.2f}%")

st.divider()

# Row 1: Sales & Profit by Category + Monthly Trend
col1, col2 = st.columns(2)

with col1:
    cat_df = (
        filtered_df.groupby("Category", as_index=False)[["Sales", "Profit"]]
        .sum()
        .sort_values("Sales", ascending=False)
    )
    fig_cat = go.Figure()
    fig_cat.add_bar(name="Sales", x=cat_df["Category"], y=cat_df["Sales"])
    fig_cat.add_bar(name="Profit", x=cat_df["Category"], y=cat_df["Profit"])
    fig_cat.update_layout(
        title="Sales & Profit by Category",
        barmode="group",
        xaxis_title="Category",
        yaxis_title="Amount ($)",
        legend_title="Metric",
    )
    st.plotly_chart(fig_cat, use_container_width=True)

with col2:
    monthly_df = (
        filtered_df.dropna(subset=["Parsed_Date"])
        .assign(Year_Month=filtered_df["Parsed_Date"].dt.to_period("M").astype(str))
        .groupby("Year_Month", as_index=False)[["Sales", "Profit"]]
        .sum()
        .sort_values("Year_Month")
    )
    fig_trend = px.line(
        monthly_df,
        x="Year_Month",
        y=["Sales", "Profit"],
        markers=True,
        title="Monthly Sales & Profit Trend",
    )
    fig_trend.update_layout(
        xaxis_title="Year - Month",
        yaxis_title="Amount ($)",
        legend_title="Metric",
    )
    st.plotly_chart(fig_trend, use_container_width=True)

# Row 2: Sales & Profit by Market + Discount Impact on Profit
col3, col4 = st.columns(2)

with col3:
    mkt_df = (
        filtered_df.groupby("Market", as_index=False)[["Sales", "Profit"]]
        .sum()
        .sort_values("Sales", ascending=False)
    )
    fig_mkt = go.Figure()
    fig_mkt.add_bar(name="Sales", x=mkt_df["Market"], y=mkt_df["Sales"])
    fig_mkt.add_bar(name="Profit", x=mkt_df["Market"], y=mkt_df["Profit"])
    fig_mkt.update_layout(
        title="Sales & Profit by Market",
        barmode="group",
        xaxis_title="Market",
        yaxis_title="Amount ($)",
        legend_title="Metric",
    )
    st.plotly_chart(fig_mkt, use_container_width=True)

with col4:
    sample_df = filtered_df.sample(min(len(filtered_df), 5000), random_state=42)
    hover_cols = [
        c for c in ["Market", "Sub.Category", "Sub_Category"]
        if c in sample_df.columns
    ]
    fig_disc = px.scatter(
        sample_df,
        x="Discount",
        y="Profit",
        color="Category",
        hover_data=hover_cols,
        title="Impact of Discount on Profit",
    )
    fig_disc.add_hline(y=0, line_dash="dash", line_color="red")
    fig_disc.update_layout(
        xaxis_title="Discount Rate",
        yaxis_title="Profit ($)",
        legend_title="Category",
    )
    st.plotly_chart(fig_disc, use_container_width=True)