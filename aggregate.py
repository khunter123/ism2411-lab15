import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# ===== Q1: Which region drives the most revenue? =====
# South was the top region with $577,070.57 in revenue, 58.1% above the regional average.
rev = df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False)
plt.figure(figsize=(8, 5))
plt.bar(rev["region"], rev["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()
top = rev.iloc[0]
avg_reg = rev["revenue"].mean()
print(f"Q1: {top['region']} led with ${top['revenue']:,.2f}, "
      f"{(top['revenue']/avg_reg-1)*100:.1f}% above the regional average.")

# ===== Q2: How does revenue trend by month? =====
# December was the peak month at $195,214.59, 30.3% above the monthly average.
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()
plt.figure(figsize=(8, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()
peak = monthly.loc[monthly["revenue"].idxmax()]
print(f"Q2: Month {int(peak['month'])} peaked at ${peak['revenue']:,.2f}, "
      f"{(peak['revenue']/monthly['revenue'].mean()-1)*100:.1f}% above the monthly average.")

# ===== Q3: What does order size look like? =====
# Mean ($388.70) is well above median ($143.00), so the distribution is right-skewed:
# a few large orders pull the mean up, so an analyst should use the median for a typical order.
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="seagreen", edgecolor="white")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()
print(f"Q3: median = ${df['revenue'].median():,.2f}, mean = ${df['revenue'].mean():,.2f}")
# If mean > median the distribution is right-skewed: a few big orders pull the
# mean up, so the median is the better measure of a typical order.

# ===== Q4: Do order sizes differ by region? =====
# Boxplot chosen because it shows median, spread and outliers per region,
# which a bar of averages would hide.
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="region", y="revenue")
plt.title("Order Size Spread by Region")
plt.xlabel("Region")
plt.ylabel("Order Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# ===== Ex 5: Seaborn version of Q1 =====
plt.figure(figsize=(8, 5))
sns.barplot(data=rev, x="region", y="revenue")
plt.title("Total Revenue by Region (Seaborn)")
plt.tight_layout()
plt.savefig("charts/q1_seaborn.png")
plt.close()
# Difference: seaborn needed less code and applied cleaner default styling
# with no manual color choice, but gave me less direct control.

# ===== Ex 6: Multiple aggregations =====
summary = df.groupby("region")["revenue"].agg(total_revenue="sum", order_count="count").reset_index()
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]
print(summary)
# Most orders: <fill in from output>. Highest average order value: <fill in from output>.
# Most orders: South (1,465). Highest average order value: North ($423.57).

# ===== Self-Assessment =====
# 1. I grouped the sales data by region and month in pandas and made charts in
#    Matplotlib and Seaborn to see revenue totals, monthly trends, and how order
#    sizes are spread out[span_1](start_span)[span_1](end_span).
# 2. South led with $577,070.57, 58.1% above the regional average, Month 12
#    peaked at $195,214.59, 30.3% above the monthly average, and order revenue has
#    a median of $143.00 and a mean of $388.70, so the median makes more sense
#    for a typical order because high-dollar orders pull the mean up[span_2](start_span)[span_2](end_span).
# 3. Picking the right chart and summary stat matters when data is skewed—using
#    the median instead of the mean and a boxplot instead of just averages—and
#    Seaborn gets a clean chart up faster while Matplotlib lets me tweak more[span_3](start_span)[span_3](end_span).