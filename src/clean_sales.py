import pandas as pd

# ==============================
# Configuration
# ==============================

input_file = "data/sales_raw.xlsx"
output_file = "data/clean_report.xlsx"

# ==============================
# Load data
# ==============================

df = pd.read_excel(input_file)
print(f"Rows BEFORE cleaning: {len(df)}")

# ==============================
# Data cleaning
# ==============================

# Standardize text fields
df["Name"] = df["Name"].str.strip().str.capitalize()
df["Product"] = df["Product"].str.strip()

# Convert and validate numeric values
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df = df.dropna(subset=["Price"])

print(f"Rows AFTER cleaning: {len(df)}")

# ==============================
# Aggregation
# ==============================

group_cols = ["Name"]

result = (
    df.groupby(group_cols, as_index=False)
    .agg(
        total_spent=("Price", "sum"),
        purchases=("Price", "count"),
        avg_price=("Price", "mean"),
        max_price=("Price", "max"),
        min_price=("Price", "min")
    )
    .sort_values(by=["total_spent", "Name"], ascending=[False, True])
)

# ==============================
# Formatting
# ==============================

result = result.round({
    "total_spent": 2,
    "avg_price": 2
})

# ==============================
# Output
# ==============================

print(result)
result.to_excel(output_file, index=False)

print(f"Report saved to: {output_file}")