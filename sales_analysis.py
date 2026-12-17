import pandas as pd
import matplotlib.pyplot as plt

# 1. Data Load
df = pd.read_csv('data/sales_data.csv')
print("Total Rows:", len(df))
print(df.head())

# 2. Data Cleaning
print("Missing Values:\n", df.isnull().sum())
df = df.drop_duplicates()
df = df.dropna()
df['Date'] = pd.to_datetime(df['Date'])
df['Total_Sales'] = df['Price'] * df['Quantity']
print("After Cleaning Rows:", len(df))

# 3. Analysis
# Monthly Sales
df['Month'] = df['Date'].dt.month
monthly = df.groupby('Month')['Total_Sales'].sum()
print("\nMonthly Sales:\n", monthly)

# Top Products
top_products = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False).head(5)
print("\nTop 5 Products:\n", top_products)

# Weekend vs Weekday
df['Day'] = df['Date'].dt.day_name()
weekend_sales = df[df['Day'].isin(['Saturday','Sunday'])]['Total_Sales'].sum()
total_sales = df['Total_Sales'].sum()
print(f"\nTotal Sales: {total_sales}")
print(f"Weekend Sales %: {round(weekend_sales/total_sales*100, 2)}%")

# 4. Save Clean Data to Excel
df.to_excel('Sales_Dashboard.xlsx', index=False)
print("\nExcel File Saved!")

# 5. Charts
plt.figure(figsize=(8,4))
monthly.plot(kind='bar', color='skyblue')
plt.title('Monthly Sales Trend')
plt.ylabel('Sales')
plt.savefig('charts/monthly_sales.png')
plt.show()

plt.figure(figsize=(8,4))
top_products.plot(kind='bar', color='orange')
plt.title('Top 5 Products by Sales')
plt.ylabel('Sales')
plt.savefig('charts/top_products.png')
plt.show()
