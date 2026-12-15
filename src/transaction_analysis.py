import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_retail.csv")

print("=" * 50)
print("MARKET BASKET ANALYSIS - TRANSACTION SUMMARY")
print("=" * 50)

# Basic statistics
print("\nTotal Transactions:", df["Invoice"].nunique())
print("Total Products:", df["StockCode"].nunique())
print("Unique Customers:", df["Customer ID"].nunique())
print("Total Countries:", df["Country"].nunique())
print("Total Records:", len(df))

# Top 10 selling products
print("\nTOP 10 SELLING PRODUCTS:")

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

# Top 10 countries
print("\nTOP 10 COUNTRIES:")

top_countries = df["Country"].value_counts().head(10)

print(top_countries)

print("\nAnalysis Completed Successfully!")