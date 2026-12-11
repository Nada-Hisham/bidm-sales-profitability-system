import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. Load CSV Files
# ==========================================

sales = pd.read_csv("Fact_Sales.csv")
customers = pd.read_csv("Dim_Customer.csv")
products = pd.read_csv("Dim_Product.csv")
dates = pd.read_csv("Dim_Date.csv")
locations = pd.read_csv("Dim_Location.csv")


# ==========================================
# 2. Check Duplicate Keys
# ==========================================

print("--- Duplicate Keys Validation ---")

print("Customer duplicate keys:", customers["Customer_Key"].duplicated().sum())
print("Product duplicate keys:", products["Product_Key"].duplicated().sum())
print("Date duplicate keys:", dates["Date_Key"].duplicated().sum())
print("Location duplicate keys:", locations["Location_Key"].duplicated().sum())


# ==========================================
# 3. Check Foreign Keys
# ==========================================

print("\n--- Foreign Keys Validation ---")

print("Customer unmatched:",
      (~sales["Customer_Key"].isin(customers["Customer_Key"])).sum())

print("Product unmatched:",
      (~sales["Product_Key"].isin(products["Product_Key"])).sum())

print("Date unmatched:",
      (~sales["Date_Key"].isin(dates["Date_Key"])).sum())

print("Location unmatched:",
      (~sales["Location_Key"].isin(locations["Location_Key"])).sum())


# ==========================================
# 4. Merge Tables
# ==========================================

df = sales.merge(customers, on="Customer_Key", how="left")
df = df.merge(products, on="Product_Key", how="left")
df = df.merge(dates, on="Date_Key", how="left")
df = df.merge(locations, on="Location_Key", how="left")

print("\n--- Merged Dataset ---")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())


# ==========================================
# 5. Calculate KPIs
# ==========================================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
profit_margin = (total_profit / total_sales) * 100
total_orders = df["Order.ID"].nunique()
average_discount = df["Discount"].mean()

print("\n--- Project KPIs ---")

print("Total Sales:", total_sales)
print("Total Profit:", round(total_profit, 2))
print("Profit Margin:", round(profit_margin, 2), "%")
print("Total Orders:", total_orders)
print("Average Discount:", round(average_discount, 4))


# ==========================================
# 6. Save Merged Dataset
# ==========================================

df.to_csv("Merged_Sales_Data.csv", index=False)

print("\nMerged dataset saved successfully!")


# ==========================================
# 7. Chart 1: Sales & Profit by Category
# ==========================================

category_data = df.groupby("Category")[["Sales", "Profit"]].sum()

category_data.plot(
    kind="bar",
    figsize=(10, 6),
    color=["skyblue", "orange"]
)

plt.title("Total Sales and Profit by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.legend(["Sales", "Profit"])
plt.tight_layout()

plt.savefig("chart1_category.png", dpi=300)
plt.show()


# ==========================================
# 8. Chart 2: Monthly Sales Trend
# ==========================================

monthly_sales = df.groupby(
    ["Year", "Month"]
)["Sales"].sum().reset_index()

monthly_sales["Date"] = pd.to_datetime(
    monthly_sales["Year"].astype(str) + "-" +
    monthly_sales["Month"].astype(str) + "-01"
)

monthly_sales = monthly_sales.sort_values("Date")

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales["Date"],
    monthly_sales["Sales"],
    marker="o",
    markersize=3
)

plt.title("Monthly Sales Trend (2011-2014)")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("chart2_sales_trend.png", dpi=300)
plt.show()


# ==========================================
# 9. Chart 3: Discount vs Profit
# ==========================================

plt.figure(figsize=(10, 6))

plt.scatter(
    df["Discount"],
    df["Profit"],
    alpha=0.3
)

plt.axhline(y=0, linestyle="--")

plt.title("Impact of Discount on Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

plt.grid(True)
plt.tight_layout()

plt.savefig("chart3_discount_profit.png", dpi=300)
plt.show()


# ==========================================
# 10. Chart 4: Market Performance
# ==========================================

market_data = df.groupby(
    "Market"
)[["Sales", "Profit"]].sum()

market_data.plot(
    kind="bar",
    figsize=(10, 6),
    color=["skyblue", "orange"]
)

plt.title("Sales and Profit by Market")
plt.xlabel("Market")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.legend(["Sales", "Profit"])
plt.grid(axis="y")
plt.tight_layout()

plt.savefig("chart4_market.png", dpi=300)
plt.show()

# ==========================================
# 11. Statistical Summary & Correlation Matrix
# ==========================================
numeric_cols = ["Sales", "Quantity", "Discount", "Profit", "Shipping.Cost"]

print("\n--- Descriptive Statistics ---")
print(df[numeric_cols].describe().round(2))

print("\n--- Correlation Matrix ---")
print(df[numeric_cols].corr().round(3))


print("\nAll Stage 4 tasks completed successfully!")
