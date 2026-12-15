import pandas as pd
from mlxtend.frequent_patterns import apriori

print("Loading shopping basket...")

basket = pd.read_csv(
    "data/processed/shopping_basket.csv",
    index_col=0,
    low_memory=False
)

print("Original Basket Shape:", basket.shape)

# Remove products purchased in fewer than 150 transactions
basket = basket.loc[:, basket.sum() >= 150]

print("Filtered Basket Shape:", basket.shape)

# Convert to memory-efficient sparse format
basket = basket.astype(pd.SparseDtype(bool, False))

print("\nRunning Optimized Apriori Algorithm...")

frequent_itemsets = apriori(
    basket,
    min_support=0.005,
    use_colnames=True,
    max_len=3,
    low_memory=True
)

# Convert product combinations into readable text
frequent_itemsets["itemsets"] = frequent_itemsets["itemsets"].apply(
    lambda x: ", ".join(sorted(x))
)

frequent_itemsets = frequent_itemsets.sort_values(
    by="support",
    ascending=False
)

print("\nTop 20 Frequent Itemsets:")
print(frequent_itemsets.head(20).to_string(index=False))

# Save results
frequent_itemsets.to_csv(
    "outputs/frequent_itemsets.csv",
    index=False
)

print("\nApriori Completed Successfully!")
print("Total Frequent Itemsets:", len(frequent_itemsets))