# Reflection Questions
# 1. I believe that the 4 charts are able to show the key finding since the labels already allow the data to be clearly displayed to 
# the viewer.
# 2. Chart 1: Region South drove $605,454.95 in revenue, which is 28.6% above the average.
#    Chart 2: Month December drove $199,684.11 in revenue, which is 26.5% above the average.
#    Chart 3: 1,227 orders are above the average.
# 3. Trying to add bar labels was slightly confusing because the format is slightly different than the rest of the plt. functions.

print("--- Exercise 1: Q1 - Revenue by Region ---")

# Which region produces the least amount of revenue?

import pandas as pd

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date']) # add in parser

by_region = df.groupby('region')['revenue'].sum().reset_index()
by_region_sorted = by_region.sort_values('revenue', ascending=False)
print(by_region_sorted)

revenue_avg_region = by_region['revenue'].mean()
by_region_sorted['percent_above_avg'] = ((by_region['revenue'] - revenue_avg_region) / revenue_avg_region) * 100
print(by_region_sorted)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 8))
bars = plt.bar(by_region_sorted['region'], by_region_sorted['revenue'], color='dodgerblue')
plt.bar_label(bars)
plt.title('Revenue by Region', fontsize=14, fontweight='bold')
plt.xlabel('Region')
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region.png', dpi=150)
# The top region is the South with a total revenue of $605,455.

print("--- Exercise 2: Q2 - Monthly Revenue Trend ---")

# Which month contained the most amount of revenue in 2025?

df['month'] = df['order_date'].dt.month_name()
monthly = df.groupby('month')['revenue'].sum().reset_index()
print(monthly)

revenue_avg_month = monthly['revenue'].mean()
monthly['percent_above_avg'] = ((monthly['revenue'] - revenue_avg_month) / revenue_avg_month) * 100
print(monthly)

plt.figure(figsize=(15, 5))
plt.plot(monthly['month'], monthly['revenue'], marker='o', color='lightcoral', linewidth=2)
plt.title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.xticks(range(0, 12))
plt.savefig('charts/q2_monthly_trend.png', dpi=150)
# The peak month is December and its percentage above average is about 26.5%

print("--- Exercise 3: Q3 - Order Size Distribution ---")

# Were there any returns (orders with negative revenue)?

median = df['revenue'].median()
print(f"Median order size: ${median:,.2f}")
mean = df['revenue'].mean()
print(f"Mean order size: ${mean:,.2f}")

orders = df['revenue']
total = 0
for order in orders:
    if order > mean:
        total += 1
print(f"Orders above average: {total}")

plt.figure(figsize=(10, 6))
plt.hist(df['revenue'], bins=20, color='darkorchid', edgecolor='black', alpha=0.8)
plt.title('Order Size Distribution')
plt.xlabel('Revenue ($)')
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig('charts/q3_order_distribution.png', dpi=150)
# The distribution is left-skewed, so the business analyst should focus more on the median.

print("--- Exercise 4: Q4 - Your Own Business Question ---")

# Which product category produced the most revenue?

by_product = df.groupby('product_category')['revenue'].sum().reset_index()
by_product_sorted = by_product.sort_values('revenue', ascending=False)

plt.figure(figsize=(14, 5))
bars = plt.bar(by_product_sorted['product_category'], by_product_sorted['revenue'], color='orange')
plt.bar_label(bars)
plt.title('Revenue by Product Category', fontsize=14, fontweight='bold')
plt.xlabel('Product Category')
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q4_custom.png', dpi=150)
# Given that the graph is sorted by several product categories, a bar chart was the best choice since line charts are best for change over
# time and histograms are best for a single category/variable.

print("--- Exercise 5: Seaborn Version ---")

import seaborn as sns

plt.figure(figsize=(10,5))
sns.barplot(data=df, x='region', y='revenue', errorbar=('ci', 95))
plt.show()
# Using seaborn requires way less lines of code than using matplotlib

print("--- Exercise 6: Multiple Aggregations ---")

by_region = df.groupby('region').agg({'revenue': 'sum', 'order_id': 'count'}).reset_index() # 'count' counts non-blank values
by_region['aov'] = by_region['revenue'] / by_region['order_id']
print(by_region.sort_values('aov', ascending=False))
# The South has the most orders while the North has the highest average order value.