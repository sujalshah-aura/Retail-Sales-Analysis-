"""Retail Sales Analysis: clean, analyze, visualize, and summarize."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 1. LOAD
df = pd.read_csv("data/sales_data.csv", parse_dates=["order_date"])
print("Raw shape:", df.shape)

# 2. CLEAN
df = df.drop_duplicates()
df["region"] = df["region"].fillna("Unknown")
df = df.dropna(subset=["sales"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["margin_pct"] = df["profit"] / df["sales"] * 100
print("Clean shape:", df.shape)

# 3. KPIs
total_sales = df["sales"].sum()
total_profit = df["profit"].sum()
kpis = {
    "Total Sales": total_sales,
    "Total Profit": total_profit,
    "Profit Margin %": total_profit / total_sales * 100,
    "Total Orders": df["order_id"].nunique(),
    "Avg Order Value": df["sales"].mean(),
}
print("\n--- KPIs ---")
for k, v in kpis.items():
    print(f"{k}: {v:,.2f}")

# 4. ANALYSIS
monthly = df.groupby("month")[["sales", "profit"]].sum()
by_category = df.groupby("category")[["sales", "profit"]].sum().sort_values("sales", ascending=False)
by_region = df.groupby("region")[["sales", "profit"]].sum().sort_values("sales", ascending=False)
top_products = df.groupby("product")["sales"].sum().sort_values(ascending=False).head(5)
discount_impact = df.groupby("discount")[["margin_pct"]].mean().round(2)

print("\n", by_category.round(0))
print("\n", discount_impact)

# 5. CHARTS
plt.style.use("seaborn-v0_8-whitegrid")

fig, ax = plt.subplots(figsize=(9, 4.5))
monthly["sales"].plot(ax=ax, marker="o", color="#2563eb")
ax.set(title="Monthly Sales Trend (2025)", xlabel="Month", ylabel="Sales (INR)")
plt.xticks(rotation=45); plt.tight_layout()
fig.savefig("charts/1_monthly_sales.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4.5))
by_category["profit"].plot(kind="bar", ax=ax, color="#16a34a")
ax.set(title="Profit by Category", xlabel="", ylabel="Profit (INR)")
plt.xticks(rotation=0); plt.tight_layout()
fig.savefig("charts/2_profit_by_category.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4.5))
top_products.sort_values().plot(kind="barh", ax=ax, color="#f59e0b")
ax.set(title="Top 5 Products by Sales", xlabel="Sales (INR)", ylabel="")
plt.tight_layout()
fig.savefig("charts/3_top_products.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4.5))
discount_impact["margin_pct"].plot(kind="bar", ax=ax, color="#dc2626")
ax.set(title="Avg Profit Margin % by Discount Level", xlabel="Discount", ylabel="Margin %")
plt.xticks(rotation=0); plt.tight_layout()
fig.savefig("charts/4_discount_vs_margin.png", dpi=150); plt.close(fig)

# 6. INSIGHTS FILE
best_month = monthly["sales"].idxmax()
insights = f"""# Key Insights
- Total sales: INR {total_sales:,.0f} | Profit: INR {total_profit:,.0f} | Margin: {kpis['Profit Margin %']:.1f}%
- Best month by sales: {best_month}
- Top category by sales: {by_category.index[0]}; top region: {by_region.index[0]}
- Top product: {top_products.index[0]}
- Margin at 0% discount: {discount_impact.loc[0.0, 'margin_pct']}% vs 20% discount: {discount_impact.loc[0.2, 'margin_pct']}%
"""
open("insights.md", "w").write(insights)
df.to_csv("data/sales_clean.csv", index=False)
print("\n", insights)
