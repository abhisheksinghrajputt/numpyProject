import numpy as np

sales = np.array([
    [1200, 1500, 1800, 2000],
    [2200, 2500, 2300, 2700],
    [800, 900, 1100, 1300],
    [3000, 3200, 3500, 3800],
    [1500, 1700, 1600, 1900]
])

# 1. Total sales
total_sales = sales.sum()

# 2. Average sales (per cell)
avg_sales = sales.mean()

# 3. Highest and lowest sales
max_sale = sales.max()
min_sale = sales.min()

# 4. Monthly revenue (sum down rows -> axis=0)
monthly_revenue = sales.sum(axis=0)

# 5. Product-wise revenue (sum across columns -> axis=1)
product_revenue = sales.sum(axis=1)

# 6. Best-performing product (0-based index)
best_product_idx = int(np.argmax(product_revenue))

# 7. Best-performing month (0-based index)
best_month_idx = int(np.argmax(monthly_revenue))

# 8. Sales above average
above_avg_sales = sales[sales > avg_sales]

# 9. Products with revenue above 8000 (0-based indices)
high_rev_products = np.where(product_revenue > 8000)[0]

# 10. Simple business report
print("=== SALES SUMMARY REPORT ===")
print(f"Total Sales:            {total_sales}")
print(f"Average Sale:           {avg_sales:.2f}")
print(f"Highest / Lowest Sale:  {max_sale} / {min_sale}")
print(f"Monthly Revenue:        {monthly_revenue.tolist()}")
print(f"Product-wise Revenue:   {product_revenue.tolist()}")
print(f"Best Product:           Product #{best_product_idx + 1} (index {best_product_idx}, revenue={product_revenue[best_product_idx]})")
print(f"Best Month:             Month #{best_month_idx + 1} (index {best_month_idx}, revenue={monthly_revenue[best_month_idx]})")
print(f"Sales > Average:        {above_avg_sales.tolist()}")
print(f"Products > 8000 rev:    {[f'Product #{i + 1}' for i in high_rev_products]}")
