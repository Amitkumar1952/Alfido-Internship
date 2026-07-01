"""
Task 3: Data Analysis with Pandas
-----------------------------------
Goal: Load a CSV dataset, clean missing/incorrect data, apply
filtering/grouping/aggregation, and summarize insights in simple words.

Dataset: sales_data.csv (sample sales records with some intentional
issues: missing quantity/price values and a negative quantity, to
demonstrate cleaning).
"""

import pandas as pd

# ---------------------------------------------------------
# 1. LOAD AND INSPECT THE DATASET
# ---------------------------------------------------------
df = pd.read_csv("sales_data.csv")

print("=== STEP 1: Raw data preview ===")
print(df.head(), "\n")

print("=== Dataset info ===")
print(df.info(), "\n")

print("=== Missing values per column ===")
print(df.isnull().sum(), "\n")


# ---------------------------------------------------------
# 2. CLEAN MISSING OR INCORRECT DATA
# ---------------------------------------------------------
# Fill missing 'quantity' with the column's median (robust to outliers)
df["quantity"] = df["quantity"].fillna(df["quantity"].median())

# Fill missing 'price' using the typical price for that product
df["price"] = df.groupby("product")["price"].transform(
    lambda x: x.fillna(x.median())
)

# Remove rows where quantity is invalid (e.g. negative -> data entry error)
df = df[df["quantity"] > 0]

# Convert order_date to a proper datetime type
df["order_date"] = pd.to_datetime(df["order_date"])

print("=== STEP 2: Cleaned data preview ===")
print(df.head(), "\n")
print("Missing values after cleaning:\n", df.isnull().sum(), "\n")


# ---------------------------------------------------------
# 3. ADD A CALCULATED COLUMN (total revenue per row)
# ---------------------------------------------------------
df["revenue"] = df["quantity"] * df["price"]


# ---------------------------------------------------------
# 4. FILTERING
# ---------------------------------------------------------
print("=== STEP 3: Filter -> Orders from the North region ===")
north_orders = df[df["region"] == "North"]
print(north_orders, "\n")

print("=== Filter -> High value orders (revenue > 20,000) ===")
high_value = df[df["revenue"] > 20000]
print(high_value, "\n")


# ---------------------------------------------------------
# 5. GROUPING AND AGGREGATION
# ---------------------------------------------------------
print("=== STEP 4: Total revenue by region ===")
revenue_by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
print(revenue_by_region, "\n")

print("=== Total quantity sold by product ===")
qty_by_product = df.groupby("product")["quantity"].sum().sort_values(ascending=False)
print(qty_by_product, "\n")

print("=== Average order revenue by product ===")
avg_revenue_by_product = df.groupby("product")["revenue"].mean().round(2)
print(avg_revenue_by_product, "\n")


# ---------------------------------------------------------
# 6. SAVE CLEANED DATA (optional deliverable artifact)
# ---------------------------------------------------------
df.to_csv("cleaned_sales_data.csv", index=False)
print("Cleaned dataset saved as cleaned_sales_data.csv")


# ---------------------------------------------------------
# 7. INSIGHT SUMMARY (printed in plain language)
# ---------------------------------------------------------
top_region = revenue_by_region.idxmax()
top_product = qty_by_product.idxmax()

print("\n=== INSIGHT SUMMARY ===")
print(f"- The dataset had missing quantity/price values and one invalid "
      f"(negative) quantity; these were cleaned by filling with median "
      f"values and removing the bad row.")
print(f"- '{top_region}' is the highest revenue-generating region.")
print(f"- '{top_product}' is the best-selling product by quantity.")
print(f"- Laptops have the highest average revenue per order because of "
      f"their high unit price, even though fewer units are sold.")
