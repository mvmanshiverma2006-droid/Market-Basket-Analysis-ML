import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("outputs/graphs", exist_ok=True)

print("Generating Project Visualizations...")

# 1. Top 10 Selling Products
df = pd.read_csv(
    "data/processed/cleaned_retail.csv",
    low_memory=False
)

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 7))
top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Best Selling Products")
plt.xlabel("Total Quantity Sold")
plt.ylabel("Product")

plt.tight_layout()
plt.savefig("outputs/graphs/top_products.png", dpi=300)
plt.close()


# 2. Top 10 Frequent Itemsets
itemsets = pd.read_csv("outputs/frequent_itemsets.csv")

top_itemsets = itemsets.nlargest(10, "support").copy()

plt.figure(figsize=(12, 7))
sns.barplot(
    data=top_itemsets,
    x="support",
    y="itemsets"
)

plt.title("Top 10 Frequent Itemsets")
plt.xlabel("Support")
plt.ylabel("Product Itemsets")

plt.tight_layout()
plt.savefig("outputs/graphs/frequent_itemsets.png", dpi=300)
plt.close()


# 3. Top 10 Association Rules
rules = pd.read_csv("outputs/association_rules.csv")

top_rules = rules.nlargest(10, "lift").copy()

top_rules["Rule"] = (
    rules["antecedents"].astype(str)
    + " → "
    + rules["consequents"].astype(str)
)

plt.figure(figsize=(13, 8))
sns.barplot(
    data=top_rules,
    x="lift",
    y="Rule"
)

plt.title("Top 10 Association Rules by Lift")
plt.xlabel("Lift")
plt.ylabel("Product Association")

plt.tight_layout()
plt.savefig("outputs/graphs/association_rules.png", dpi=300)
plt.close()


print("\nAll Visualizations Generated Successfully!")
print("1. Top Products Graph")
print("2. Frequent Itemsets Graph")
print("3. Association Rules Graph")
print("Location: outputs/graphs/")