import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import textwrap
import os

from mlxtend.frequent_patterns import fpgrowth, association_rules

print("Loading shopping basket...")

basket = pd.read_csv(
    "data/processed/shopping_basket.csv",
    index_col=0,
    low_memory=False
)

basket = basket.loc[:, basket.sum() >= 150]
basket = basket.astype(pd.SparseDtype(bool, False))

print("Generating frequent itemsets...")

itemsets = fpgrowth(
    basket,
    min_support=0.005,
    use_colnames=True,
    max_len=3
)

rules = association_rules(
    itemsets,
    metric="confidence",
    min_threshold=0.30
)

rules = rules[rules["lift"] > 1]

G = nx.Graph()

for _, row in rules.iterrows():
    if len(row["antecedents"]) == 1 and len(row["consequents"]) == 1:
        product1 = next(iter(row["antecedents"]))
        product2 = next(iter(row["consequents"]))

        if product1 != product2:
            G.add_edge(product1, product2, weight=row["lift"])

top_nodes = sorted(
    G.degree(),
    key=lambda x: x[1],
    reverse=True
)[:15]

top_products = [node for node, degree in top_nodes]

small_G = G.subgraph(top_products).copy()
small_G.remove_nodes_from(list(nx.isolates(small_G)))

print("\nFinal Network:")
print("Products:", small_G.number_of_nodes())
print("Connections:", small_G.number_of_edges())

labels = {
    node: "\n".join(textwrap.wrap(node, width=17))
    for node in small_G.nodes()
}

os.makedirs("outputs/graphs", exist_ok=True)

plt.figure(figsize=(28, 22))

pos = nx.spring_layout(
    small_G,
    seed=42,
    k=4.0,
    iterations=300
)

nx.draw_networkx_edges(
    small_G,
    pos,
    width=1.2,
    alpha=0.35
)

nx.draw_networkx_nodes(
    small_G,
    pos,
    node_size=6000
)

nx.draw_networkx_labels(
    small_G,
    pos,
    labels=labels,
    font_size=12,
    font_weight="bold"
)

plt.title(
    "Top 15 Product Relationship Network",
    fontsize=24,
    pad=30
)

plt.axis("off")
plt.tight_layout()

plt.savefig(
    "outputs/graphs/product_network_readable.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nReadable Product Network Saved Successfully!")
print("File: outputs/graphs/product_network_readable.png")