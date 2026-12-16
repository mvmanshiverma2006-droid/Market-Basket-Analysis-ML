import time
import pandas as pd
from mlxtend.frequent_patterns import apriori, fpgrowth

print("Loading shopping basket...")

basket = pd.read_csv(
    "data/processed/shopping_basket.csv",
    index_col=0,
    low_memory=False
)

basket = basket.loc[:, basket.sum() >= 150]
basket = basket.astype(pd.SparseDtype(bool, False))

print("Basket Shape:", basket.shape)

results = []

# Apriori execution time
print("\nRunning Apriori...")
start = time.perf_counter()

apriori_result = apriori(
    basket,
    min_support=0.005,
    use_colnames=True,
    max_len=3,
    low_memory=True
)

apriori_time = time.perf_counter() - start

results.append({
    "Algorithm": "Apriori",
    "Execution_Time_Seconds": round(apriori_time, 4),
    "Frequent_Itemsets": len(apriori_result)
})

print("Apriori Time:", round(apriori_time, 4), "seconds")

# FP-Growth execution time
print("\nRunning FP-Growth...")
start = time.perf_counter()

fpgrowth_result = fpgrowth(
    basket,
    min_support=0.005,
    use_colnames=True,
    max_len=3
)

fpgrowth_time = time.perf_counter() - start

results.append({
    "Algorithm": "FP-Growth",
    "Execution_Time_Seconds": round(fpgrowth_time, 4),
    "Frequent_Itemsets": len(fpgrowth_result)
})

print("FP-Growth Time:", round(fpgrowth_time, 4), "seconds")

comparison = pd.DataFrame(results)

comparison.to_csv(
    "outputs/algorithm_comparison.csv",
    index=False
)

print("\nALGORITHM PERFORMANCE COMPARISON")
print(comparison.to_string(index=False))

print("\nComparison saved to outputs/algorithm_comparison.csv")
