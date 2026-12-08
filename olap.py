
import pandas as pd

fact_sales = pd.read_csv("Fact_Sales.csv")
dim_product = pd.read_csv("Dim_Product.csv")
dim_location = pd.read_csv("Dim_Location.csv")
dim_date = pd.read_csv("Dim_Date.csv")
dim_customer = pd.read_csv("Dim_Customer.csv")

df = (
    fact_sales.merge(dim_product, on="Product_Key", how="left")
    .merge(dim_location, on="Location_Key", how="left")
    .merge(dim_date, on="Date_Key", how="left")
    .merge(dim_customer, on="Customer_Key", how="left")
)

latest_year = df["Year"].max()
top_market = df["Market"].dropna().mode()[0]

print(f"\n--- 1. SLICE (Year == {latest_year} across Category) ---")
slice_df = (
    df[df["Year"] == latest_year]
    .groupby("Category", as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values(by="Sales", ascending=False)
)
print(slice_df.to_string(index=False))

print(f"\n--- 2. DICE (Year == {latest_year}, Market == '{top_market}', Segment == 'Consumer') ---")
dice_df = (
    df[
        (df["Year"] == latest_year)
        & (df["Market"] == top_market)
        & (df["Segment"] == "Consumer")
    ]
    .groupby(["Category", "Region"], as_index=False)[["Sales", "Profit", "Quantity"]]
    .sum()
    .sort_values(by="Sales", ascending=False)
)
print(dice_df.head(10).to_string(index=False))

print("\n--- 3. ROLL-UP (Aggregating Sales & Profit by Year & Quarter) ---")
rollup_df = (
    df.groupby(["Year", "Quarter"], as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values(by=["Year", "Quarter"])
)
print(rollup_df.to_string(index=False))

print("\n--- 4. DRILL-DOWN (Market -> Region -> Top Countries by Sales) ---")
drilldown_df = (
    df.groupby(["Market", "Region", "Country"], as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values(by="Sales", ascending=False)
)
print(drilldown_df.head(15).to_string(index=False))

print("\n--- 5. PIVOT (Sales by Category and Customer Segment) ---")
pivot_df = df.pivot_table(
    index="Category",
    columns="Segment",
    values="Sales",
    aggfunc="sum",
    fill_value=0,
).round(2)
print(pivot_df.to_string())
