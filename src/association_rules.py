import pandas as pd
from mlxtend.frequent_patterns import fpgrowth, association_rules

print("Loading shopping basket...")

basket = pd.read_csv(
    "data/processed/shopping_basket.csv",
    index_col=0,
    low_memory=False
)

# Same filtering used in previous algorithms
basket = basket.loc[:, basket.sum() >= 150]

basket = basket.astype(pd.SparseDtype(bool, False))

print("Basket Shape:", basket.shape)

print("\nGenerating Frequent Itemsets...")

frequent_itemsets = fpgrowth(
    basket,
    min_support=0.005,
    use_colnames=True,
    max_len=3
)

print("Frequent Itemsets:", len(frequent_itemsets))

print("\nGenerating Association Rules...")

rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.30
)

# Keep rules with lift greater than 1
rules = rules[rules["lift"] > 1].copy()

# Convert product combinations into readable text
rules["antecedents"] = rules["antecedents"].apply(
    lambda x: ", ".join(sorted(x))
)

rules["consequents"] = rules["consequents"].apply(
    lambda x: ", ".join(sorted(x))
)

# Sort by lift
rules = rules.sort_values(
    by="lift",
    ascending=False
)

# Select important columns
result = rules[
    ["antecedents", "consequents", "support",
     "confidence", "lift"]
]

print("\nTOP 20 ASSOCIATION RULES:")
print(result.head(20).to_string(index=False))

# Save results
result.to_csv(
    "outputs/association_rules.csv",
    index=False
)

print("\nAssociation Rule Mining Completed!")
print("Total Rules Found:", len(result))
print("Results saved: outputs/association_rules.csv")