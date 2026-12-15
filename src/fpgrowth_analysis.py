import pandas as pd
from mlxtend.frequent_patterns import fpgrowth

print("Loading shopping basket...")

basket = pd.read_csv(
    "data/processed/shopping_basket.csv",
    index_col=0,
    low_memory=False
)

# Same filtering as Apriori for fair comparison
basket = basket.loc[:, basket.sum() >= 150]

# Memory-efficient sparse format
basket = basket.astype(pd.SparseDtype(bool, False))

print("Basket Shape:", basket.shape)
print("\nRunning FP-Growth Algorithm...")

frequent_itemsets = fpgrowth(
    basket,
    min_support=0.005,
    use_colnames=True,
    max_len=3
)

# Make itemsets readable
frequent_itemsets["itemsets"] = frequent_itemsets["itemsets"].apply(
    lambda x: ", ".join(sorted(x))
)

frequent_itemsets = frequent_itemsets.sort_values(
    by="support",
    ascending=False
)

print("\nTop 20 FP-Growth Itemsets:")
print(frequent_itemsets.head(20).to_string(index=False))

# Save results
frequent_itemsets.to_csv(
    "outputs/fpgrowth_itemsets.csv",
    index=False
)

print("\nFP-Growth Completed Successfully!")
print("Total Frequent Itemsets:", len(frequent_itemsets))