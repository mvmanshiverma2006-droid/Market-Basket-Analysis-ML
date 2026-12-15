import pandas as pd

print("Loading association rules...")

rules = pd.read_csv("outputs/association_rules.csv")

def recommend_products(product_name, top_n=5):

    product_name = product_name.strip().upper()

    # Match exact product as antecedent
    recommendations = rules[
        rules["antecedents"].str.strip() == product_name
    ].copy()

    # Sort by confidence and lift
    recommendations = recommendations.sort_values(
        by=["confidence", "lift"],
        ascending=False
    )

    # Remove duplicate recommendations
    recommendations = recommendations.drop_duplicates(
        subset=["consequents"]
    )

    print(f"\nRecommendations for: {product_name}")
    print("-" * 60)

    if recommendations.empty:
        print("No recommendations found.")
        return

    for _, row in recommendations.head(top_n).iterrows():

        print("Recommended Product:", row["consequents"])
        print("Support:", round(row["support"] * 100, 2), "%")
        print("Confidence:", round(row["confidence"] * 100, 2), "%")
        print("Lift:", round(row["lift"], 2))
        print("-" * 40)


recommend_products("HERB MARKER CHIVES")