import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, silhouette_score

# 1. Load clean Star Schema tables
fact = pd.read_csv('Fact_Sales.csv')
cust = pd.read_csv('Dim_Customer.csv')
prod = pd.read_csv('Dim_Product.csv')
loc  = pd.read_csv('Dim_Location.csv')

# =========================================================================
# MODEL 1: CLUSTERING (K-Means Customer Segmentation)
# =========================================================================
print("\n========== MODEL 1: K-MEANS CUSTOMER SEGMENTATION ==========")

# Aggregate customer-level metrics (Total Sales, Total Profit, Order Count)
customer_df = fact.groupby('Customer_Key').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum'),
    Order_Count=('Order.ID', 'nunique')
).reset_index()

# Standardize features prior to K-Means clustering
scaler = StandardScaler()
X_scaled = scaler.fit_transform(customer_df[['Total_Sales', 'Total_Profit', 'Order_Count']])

# Train K-Means model with 3 customer clusters
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
customer_df['Cluster'] = kmeans.fit_predict(X_scaled)
sil_score = silhouette_score(X_scaled, customer_df['Cluster'])
print(f"Silhouette Score: {sil_score:.3f}")

# Display summary statistics for each cluster
cluster_summary = customer_df.groupby('Cluster').agg(
    Customers_Count=('Customer_Key', 'count'),
    Avg_Sales=('Total_Sales', 'mean'),
    Avg_Profit=('Total_Profit', 'mean'),
    Avg_Orders=('Order_Count', 'mean')
).round(2)
print(cluster_summary)

# Generate and save customer segmentation scatter plot
plt.figure(figsize=(8, 5))
for c in sorted(customer_df['Cluster'].unique()):
    subset = customer_df[customer_df['Cluster'] == c]
    plt.scatter(subset['Total_Sales'], subset['Total_Profit'], label=f'Cluster {c}', alpha=0.6)
plt.title('Customer Segmentation (K-Means Clustering)')
plt.xlabel('Total Sales ($)')
plt.ylabel('Total Profit ($)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('cluster_plot.png', dpi=300)
plt.close()
print("Saved: cluster_plot.png")

# =========================================================================
# MODEL 2: CLASSIFICATION (Random Forest - Profitable vs Non-Profitable Order Lines)
# =========================================================================
print("\n========== MODEL 2: RANDOM FOREST CLASSIFICATION ==========")

# Merge Fact_Sales with Product and Location dimensions
df_clf = (fact
          .merge(prod[['Product_Key', 'Category']], on='Product_Key')
          .merge(loc[['Location_Key', 'Market']], on='Location_Key'))

# Define binary target variable: 1 = Profitable (Profit > 0), 0 = Non-Profitable (Profit <= 0)
df_clf['Is_Profitable'] = (df_clf['Profit'] > 0).astype(int)

# Prepare features and one-hot encode categorical variables
features = pd.get_dummies(df_clf[['Quantity', 'Discount', 'Shipping.Cost', 'Category', 'Market']], drop_first=True)
target = df_clf['Is_Profitable']

# Split dataset into 80% training and 20% testing sets
X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)

# Train Random Forest classifier
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)

# Predict on test set and evaluate model accuracy
y_pred = rf.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {acc * 100:.2f}%\n")
print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=['Non-Profitable (0)', 'Profitable (1)']))

# Plot and save feature importance chart
importances = pd.Series(rf.feature_importances_, index=features.columns).sort_values(ascending=True)
plt.figure(figsize=(8, 5))
importances.plot(kind='barh', color='#1f4e78')
plt.title('Feature Importance for Order-Line Profitability (Random Forest)')
plt.xlabel('Importance Score')
plt.tight_layout()
plt.savefig('feature_importance.png', dpi=300)
plt.close()
print("Saved: feature_importance.png")