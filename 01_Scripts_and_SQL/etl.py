import pandas as pd

# 1. Read the original dataset
df = pd.read_csv("superstore.csv")

rows_before = len(df)

# 2. Clean the data
df = df.dropna(how="all")

# Remove spaces from text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Replace empty strings with missing values
df = df.replace(r"^\s*$", pd.NA, regex=True)

# Remove completely duplicated rows
df = df.drop_duplicates()

# Convert dates
df["Order.Date"] = pd.to_datetime(
    df["Order.Date"], errors="coerce"
)

df["Ship.Date"] = pd.to_datetime(
    df["Ship.Date"], errors="coerce"
)

# Remove rows with invalid dates
df = df.dropna(subset=["Order.Date", "Ship.Date"])

# 3. Create Dim_Customer
dim_customer = (
    df[["Customer.ID", "Customer.Name", "Segment"]]
    .drop_duplicates(subset=["Customer.ID"])
    .sort_values("Customer.ID")
    .reset_index(drop=True)
)

dim_customer.insert(
    0, "Customer_Key", range(1, len(dim_customer) + 1)
)

# 4. Create Dim_Product
dim_product = (
    df[["Product.ID", "Product.Name", "Category", "Sub.Category"]]
    .drop_duplicates(subset=["Product.ID"])
    .sort_values("Product.ID")
    .reset_index(drop=True)
)

dim_product.insert(
    0, "Product_Key", range(1, len(dim_product) + 1)
)

# 5. Create Dim_Location
location_columns = [
    "Market", "Market2", "Region",
    "Country", "State", "City"
]

dim_location = (
    df[location_columns]
    .drop_duplicates()
    .sort_values(location_columns)
    .reset_index(drop=True)
)

dim_location.insert(
    0, "Location_Key", range(1, len(dim_location) + 1)
)

# 6. Create Dim_Date
dates = df["Order.Date"].drop_duplicates().sort_values()

dim_date = pd.DataFrame({
    "Full_Date": dates
})

dim_date["Date_Key"] = (
    dim_date["Full_Date"].dt.strftime("%Y%m%d").astype(int)
)

dim_date["Year"] = dim_date["Full_Date"].dt.year
dim_date["Quarter"] = dim_date["Full_Date"].dt.quarter
dim_date["Month"] = dim_date["Full_Date"].dt.month
dim_date["Month_Name"] = dim_date["Full_Date"].dt.month_name()
dim_date["Day"] = dim_date["Full_Date"].dt.day

dim_date = dim_date.reset_index(drop=True)

# 7. Create Fact_Sales
fact_sales = df[[
    "Row.ID", "Order.ID", "Order.Priority",
    "Order.Date", "Ship.Date", "Ship.Mode",
    "Customer.ID", "Product.ID",
    *location_columns,
    "Sales", "Quantity", "Discount",
    "Profit", "Shipping.Cost"
]].copy()

# Add Customer Key
fact_sales = fact_sales.merge(
    dim_customer[["Customer.ID", "Customer_Key"]],
    on="Customer.ID",
    how="left"
)

# Add Product Key
fact_sales = fact_sales.merge(
    dim_product[["Product.ID", "Product_Key"]],
    on="Product.ID",
    how="left"
)

# Add Location Key
fact_sales = fact_sales.merge(
    dim_location,
    on=location_columns,
    how="left"
)

# Add Date Key
date_mapping = dim_date[["Full_Date", "Date_Key"]]

fact_sales = fact_sales.merge(
    date_mapping,
    left_on="Order.Date",
    right_on="Full_Date",
    how="left"
)

# Keep the required fact columns
fact_sales = fact_sales[[
    "Row.ID", "Order.ID", "Order.Priority",
    "Ship.Date", "Ship.Mode",
    "Customer_Key", "Product_Key",
    "Location_Key", "Date_Key",
    "Sales", "Quantity", "Discount",
    "Profit", "Shipping.Cost"
]]

# 8. Save the five tables directly in the project root directory
tables = {
    "Fact_Sales": fact_sales,
    "Dim_Customer": dim_customer,
    "Dim_Product": dim_product,
    "Dim_Location": dim_location,
    "Dim_Date": dim_date
}

for name, table in tables.items():
    table.to_csv(
        f"{name}.csv",
        index=False,
        encoding="utf-8-sig"
    )

# 9. Save cleaning report
rows_after = len(df)

with open("Cleaning_Report.txt", "w") as file:
    file.write(f"Rows Before Cleaning: {rows_before}\n")
    file.write(f"Rows After Cleaning: {rows_after}\n")
    file.write(f"Removed Rows: {rows_before - rows_after}\n")

# 10. Display results
print("ETL Completed Successfully!")

print("\nRows Before:", rows_before)
print("Rows After:", rows_after)

print("\nTable Sizes:")
for name, table in tables.items():
    print(name, ":", len(table), "rows")
