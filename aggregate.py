# ISM2411 - Lab 15: Aggregate & Chart
# Owen Arline

# Self-Assessment 1:
# I think the four charts are easy to understand because
# they have descriptive titles and labeled axes.
# Adding dollar amounts directly above the bars could
# make the revenue comparisons even easier to understand.

# Self-Assessment 2:
# Chart 1: The South generated $605,454.95 in revenue,
# which was 96.47% higher than the East.

# Chart 2: December generated $199,684.11 in revenue,
# which was 26.48% above the monthly average.

# Chart 3: The mean order value was $409.32, compared
# to a median of $144.99. This suggests that larger
# orders pull the average upward.

# Self-Assessment 3:
# The most difficult part was learning how to use Seaborn
# and replace the original Matplotlib chart. This lab
# helped me understand how to aggregate data, select
# appropriate charts, and explain numerical findings.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load cleaned dataset from Lab 14
df = pd.read_csv("data/clean_sales.csv")
# --------------------------------------------------
# Exercise 1: Revenue by Region
# Which region generates the most total revenue?
# --------------------------------------------------
regional_revenue = df.groupby("region")["revenue"].sum().reset_index()

# Sort from highest to lowest revenue
regional_revenue = regional_revenue.sort_values(
    "revenue", ascending=False
)

print("\nRevenue by region:")
print(regional_revenue.to_string(index=False))

# Create bar chart
plt.figure(figsize=(10, 6))

sns.barplot(
    data=regional_revenue,
    x="region",
    y="revenue",
    color="steelblue",
    errorbar=None
)

# Seaborn makes the code easier to read by allowing
# DataFrame column names to be referenced directly.

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()

# Save chart
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

# Identify the region with the highest revenue
top_region = regional_revenue.iloc[0]

print(f"\n{top_region['region']} generated the highest "
      f"revenue at ${top_region['revenue']:,.2f}.")
# The South generated the highest total revenue at $605,454.95.
# --------------------------------------------------
# Exercise 2: Monthly Revenue Trend
# How does total revenue change throughout the year?
# --------------------------------------------------
# Convert order dates to datetime
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

# Extract the month
df["month"] = df["order_date"].dt.month

# Calculate total revenue by month
monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

print("\nRevenue by month:")
print(monthly_revenue.round(2))

# Create line chart
plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="steelblue"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)
plt.tight_layout()

# Save chart
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

# Identify peak month and percentage above average
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()

percent_above = (
    (peak_revenue - average_revenue) / average_revenue
) * 100

print(f"\nPeak month: {peak_month}")
print(f"Peak revenue: ${peak_revenue:,.2f}")
print(f"Average monthly revenue: ${average_revenue:,.2f}")
print(f"Percentage above average: {percent_above:.2f}%")

# December generated the highest revenue at $199,684.11,
# which was 26.48% above the average monthly revenue.
# --------------------------------------------------
# Exercise 3: Order Size Distribution
# What is the distribution of individual order values?
# --------------------------------------------------
# Calculate mean and median order size
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print("\nOrder size distribution:")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

# Create histogram
plt.figure(figsize=(10, 6))

plt.hist(
    df["revenue"],
    bins=20,
    color="steelblue",
    edgecolor="black"
)

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()

# Save chart
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()

# The distribution is right-skewed, with a mean of $409.32
# and a median of $144.99, making the median more useful
# for understanding the typical order size because large
# orders can inflate the mean.

# --------------------------------------------------
# Exercise 4: Custom Business Question
# Which product category generates the most revenue?
# --------------------------------------------------
category_revenue = df.groupby("product_category")["revenue"].sum()
category_revenue = category_revenue.sort_values(ascending=False)

print("\nRevenue by product category:")
print(category_revenue.round(2))

# A bar chart allows managers to easily compare
# total revenue across different product categories.

plt.figure(figsize=(10, 6))

plt.bar(
    category_revenue.index,
    category_revenue.values,
    color="seagreen"
)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()

# Save chart
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()

print(f"\nHighest revenue category: {category_revenue.idxmax()}")
print(f"Total revenue: ${category_revenue.max():,.2f}")

# Electronics generated the most revenue at $622,376.87.
# Management could use this information when planning
# inventory purchases and marketing campaigns.

# Exercise 6: Multiple aggregations

regional_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

# Calculate average order value
regional_summary["average_order_value"] = (
    regional_summary["total_revenue"] /
    regional_summary["order_count"]
)

print("\nRegional summary:")
print(regional_summary.round(2).to_string())

# Identify the region with the most orders
print("\nRegion with the most orders:")
print(regional_summary["order_count"].idxmax())

# Identify the region with the highest average order value
print("\nRegion with the highest average order value:")
print(regional_summary["average_order_value"].idxmax())

print(f"Highest average order value: "
      f"${regional_summary['average_order_value'].max():,.2f}")

# The South had the most orders with 1,465.
# The North had the highest average order value at $454.00.
# Although the South generated more total revenue, customers
# in the North spent more per order on average.

