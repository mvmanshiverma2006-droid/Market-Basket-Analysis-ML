import pandas as pd
import os

print("Loading project data...")

df = pd.read_csv(
    "data/processed/cleaned_retail.csv",
    low_memory=False
)

rules = pd.read_csv("outputs/association_rules.csv")

# Top selling products
top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Best product associations
top_rules = rules.sort_values(
    by=["support", "confidence"],
    ascending=False
).head(10)

# Business insights
insights = []

insights.append("=" * 60)
insights.append("MARKET BASKET ANALYSIS - BUSINESS INSIGHTS")
insights.append("=" * 60)

insights.append("\n1. TOP SELLING PRODUCTS")
insights.append("-" * 40)

for product, quantity in top_products.items():
    insights.append(f"{product}: {quantity} units sold")

insights.append("\n2. PRODUCT ASSOCIATION INSIGHTS")
insights.append("-" * 40)

for _, row in top_rules.iterrows():
    insights.append(
        f"\nCustomers purchasing {row['antecedents']} "
        f"also tend to purchase {row['consequents']}."
    )
    insights.append(f"Support: {row['support'] * 100:.2f}%")
    insights.append(f"Confidence: {row['confidence'] * 100:.2f}%")
    insights.append(f"Lift: {row['lift']:.2f}")

insights.append("\n3. BUSINESS STRATEGIES")
insights.append("-" * 40)

insights.append(
    "\nProduct Bundling:\n"
    "Combine frequently associated products into special bundles "
    "to encourage customers to purchase multiple items."
)

insights.append(
    "\nCross-Selling:\n"
    "Recommend related products on the shopping website "
    "based on customers' current selections."
)

insights.append(
    "\nStore Layout Optimization:\n"
    "Place frequently associated products near each other "
    "to improve product discovery and shopping convenience."
)

insights.append(
    "\nInventory Management:\n"
    "Use frequently purchased product patterns to support "
    "stock planning and reduce the risk of stock shortages."
)

insights.append(
    "\nTargeted Promotions:\n"
    "Create promotional offers for products that show "
    "strong purchasing associations."
)

insights.append("\n4. ANALYSIS LIMITATIONS")
insights.append("-" * 40)

insights.append(
    "\nAssociation rules indicate purchasing patterns, "
    "not cause-and-effect relationships. Business decisions "
    "should also consider support, sales volume, profit margins "
    "and customer demand."
)

# Save report
os.makedirs("reports", exist_ok=True)

with open(
    "reports/business_insights.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write("\n".join(insights))

# Save recommendations
top_rules.to_csv(
    "outputs/business_recommendations.csv",
    index=False
)

print("\nBusiness Insights Generated Successfully!")
print("Report: reports/business_insights.txt")
print("Recommendations: outputs/business_recommendations.csv")