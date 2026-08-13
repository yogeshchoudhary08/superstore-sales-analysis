import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1. Load Data
# ------------------------------------------------------------
df = pd.read_csv("D:\\archive\\Sample - Superstore.csv", encoding='latin1')

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

print("Dataset shape:", df.shape)
print("Missing values:\n", df.isnull().sum().sum(), "total nulls")

# ------------------------------------------------------------
# 2. Basic Exploration
# ------------------------------------------------------------
print("\nUnique Categories:", df['Category'].unique())
print("Unique Regions:", df['Region'].unique())
print("Date range:", df['Order Date'].min(), "to", df['Order Date'].max())

# ------------------------------------------------------------
# 3. Groupby Analysis
# ------------------------------------------------------------
print("\nCategory-wise total Sales:\n", df.groupby('Category')['Sales'].sum())
print("\nRegion-wise total Profit:\n", df.groupby('Region')['Profit'].sum())
print("\nSub-Category wise total Quantity sold:\n", df.groupby('Sub-Category')['Quantity'].sum())
print("\nSegment-wise average Discount:\n", df.groupby('Segment')['Discount'].mean())

# ------------------------------------------------------------
# 4. Loss-Making Orders Analysis
# ------------------------------------------------------------
loss_orders = df[df['Profit'] < 0]
total_loss = loss_orders['Profit'].sum()
avg_discount_loss = loss_orders['Discount'].mean()
avg_discount_overall = df['Discount'].mean()

print(f"\nLoss-making orders: {len(loss_orders)} out of {len(df)} ({len(loss_orders)/len(df)*100:.1f}%)")
print(f"Total loss amount: {total_loss:.2f}")
print(f"Average discount on loss-making orders: {avg_discount_loss:.2%}")
print(f"Average discount overall: {avg_discount_overall:.2%}")

# ------------------------------------------------------------
# 5. Time-based Analysis
# ------------------------------------------------------------
year_sales = df.groupby('Year')['Sales'].sum()
month_sales = df.groupby('Month')['Sales'].sum()
print("\nYear-wise total Sales:\n", year_sales)
print("\nMonth-wise total Sales:\n", month_sales)

# ------------------------------------------------------------
# 6. Visualizations
# ------------------------------------------------------------

# 6.1 Year-wise Total Sales - Bar Chart
plt.figure(figsize=(8, 5))
plt.bar(year_sales.index, year_sales.values, color='steelblue')
plt.title('Year-wise Total Sales')
plt.xlabel('Year')
plt.ylabel('Total Sales')
plt.xticks(year_sales.index)
plt.tight_layout()
plt.savefig('year_wise_sales.png')
plt.show()

# 6.2 Region-wise Total Profit - Bar Chart
region_profit = df.groupby('Region')['Profit'].sum()
plt.figure(figsize=(8, 5))
plt.bar(region_profit.index, region_profit.values, color='seagreen')
plt.title('Region-wise Total Profit')
plt.xlabel('Regions')
plt.ylabel('Profit')
plt.tight_layout()
plt.savefig('region_wise_profit.png')
plt.show()

# 6.3 Year-wise Sales Trend - Line Chart
plt.figure(figsize=(8, 5))
plt.plot(year_sales.index, year_sales.values, color='blue', marker='o')
plt.title('Year-wise Sales Trend')
plt.xlabel('Year')
plt.ylabel('Total Sales')
plt.xticks(year_sales.index)
plt.tight_layout()
plt.savefig('year_wise_sales_trend.png')
plt.show()

# 6.4 Month-wise Sales Trend - Line Chart (Seasonality)
plt.figure(figsize=(8, 5))
plt.plot(month_sales.index, month_sales.values, color='orange', marker='o')
plt.title('Month-wise Sales Trend (Seasonality)')
plt.xlabel('Months')
plt.ylabel('Total Sales')
plt.xticks(range(1, 13), ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                           'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
plt.grid()
plt.tight_layout()
plt.savefig('month_wise_sales_trend.png')
plt.show()

# 6.5 Discount vs Profit - Scatter Plot
plt.figure(figsize=(8, 6))
plt.scatter(df['Discount'], df['Profit'], alpha=0.5, color='purple')
plt.title('Discount vs Profit Relationship')
plt.xlabel('Discount')
plt.ylabel('Profit')
plt.tight_layout()
plt.savefig('discount_vs_profit_scatter.png')
plt.show()

# 6.6 Segment-wise Sales - Pie Chart
segment_sales = df.groupby('Segment')['Sales'].sum()
plt.figure(figsize=(8, 6))
plt.pie(segment_sales, labels=segment_sales.index, autopct='%1.1f%%')
plt.title('Segment-wise Sales Distribution')
plt.tight_layout()
plt.savefig('segment_sales_pie.png')
plt.show()

# ------------------------------------------------------------
# Key Insights (for README):
# 1. Sales grew ~50% from 2014 to 2017, with a slight dip in 2015.
# 2. Strong seasonality: Sep-Dec generates 3-5x higher sales than Jan-Feb.
# 3. ~18.7% of orders (1,871 out of 9,994) were loss-making.
# 4. Loss-making orders carried a 48% average discount vs. 15.6% overall -
#    discounts above ~40% consistently erode profitability.
# 5. West and East regions are the most profitable; Central is the weakest.
# 6. Consumer segment drives over half (50.6%) of total sales.
# ------------------------------------------------------------
