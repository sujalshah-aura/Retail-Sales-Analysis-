# Retail Sales Analysis (Python + SQL)

**Goal:** Find out what drives sales and profit for a retail business, and give recommendations.

**Tools:** Python (pandas, matplotlib), MySQL

**Dataset:** Sample retail data, 2,500 orders for 2025 (order date, region, category, product, quantity, discount, sales, profit). Generated with `generate_data.py`. Can be swapped for any real dataset (e.g. Kaggle Superstore).

## Steps
1. **Cleaning:** removed duplicate orders, filled missing regions as "Unknown", dropped rows without a sales value
2. **KPIs:** total sales, profit, margin %, average order value
3. **Analysis:** monthly trend, category/region/product performance, impact of discounts on margin
4. **SQL:** the same questions answered with GROUP BY, window functions (RANK, LAG) and a CTE (`sql/queries.sql`)
5. **Charts:** saved in `charts/`

## Key findings
- Electronics gives about 80% of sales and most of the profit
- Margin drops from ~17.8% with no discount to ~4% at 20% discount
- Top product: Laptop; top region: North

## Recommendations
- Limit discounts above 10% on high-value items
- Focus marketing and stock on Electronics and the North region
- Investigate low-margin Stationery and Accessories

## How to run
```
pip install -r requirements.txt
python generate_data.py
python analysis.py
```
