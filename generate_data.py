"""Creates a sample retail sales dataset (data/sales_data.csv).
Replace this with a real dataset (e.g. Kaggle 'Superstore') if you want."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 2500

products = {
    "Laptop": ("Electronics", 55000), "Smartphone": ("Electronics", 22000),
    "Headphones": ("Electronics", 2500), "Office Chair": ("Furniture", 7000),
    "Study Table": ("Furniture", 5500), "Bookshelf": ("Furniture", 4200),
    "Notebook Pack": ("Stationery", 300), "Pen Set": ("Stationery", 150),
    "Backpack": ("Accessories", 1800), "Water Bottle": ("Accessories", 600),
}
regions = ["North", "South", "East", "West"]
segments = ["Consumer", "Corporate", "Home Office"]

names = rng.choice(list(products), n)
dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
qty = rng.integers(1, 6, n)
discount = rng.choice([0, 0.05, 0.10, 0.20], n, p=[0.5, 0.2, 0.2, 0.1])
price = np.array([products[p][1] for p in names])
sales = price * qty * (1 - discount)
profit = sales * rng.uniform(0.05, 0.30, n) - (discount * 0.5 * price * qty)

df = pd.DataFrame({
    "order_id": [f"ORD{i:05d}" for i in range(1, n + 1)],
    "order_date": dates.strftime("%Y-%m-%d"),
    "region": rng.choice(regions, n),
    "segment": rng.choice(segments, n),
    "category": [products[p][0] for p in names],
    "product": names,
    "quantity": qty,
    "discount": discount,
    "sales": sales.round(2),
    "profit": profit.round(2),
})

# add a few messy rows so the cleaning step is real
df.loc[rng.choice(n, 25, replace=False), "region"] = None
df.loc[rng.choice(n, 20, replace=False), "sales"] = None
df = pd.concat([df, df.sample(15, random_state=1)])  # duplicates
df.to_csv("data/sales_data.csv", index=False)
print("Created data/sales_data.csv with", len(df), "rows")
