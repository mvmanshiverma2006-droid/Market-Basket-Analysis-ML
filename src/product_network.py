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

# Product popularity based on transaction frequency
popularity = basket.sum(axis=0).to_dict()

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
            if G.has_edge(product1, product2):
                G[product1][product2]["weight"] = max(
                    G[product1][product2]["weight"],
                    row["lift"]
                )
            else:
                G.add_edge(
                    product1,
                    product2,
                    weight=row["lift"]
                )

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

# Node size based on product popularity
node_popularity = [
    popularity.get(node, 0)
    for node in small_G.nodes()
]

min_pop = min(node_popularity)
max_pop = max(node_popularity)

node_sizes = [
    3000 + 5000 * (value - min_pop) / (max_pop - min_pop)
    if max_pop > min_pop else 5500
    for value in node_popularity
]

# Edge thickness based on Lift
edge_weights = [
    small_G[u][v]["weight"]
    for u, v in small_G.edges()
]

min_lift = min(edge_weights)
max_lift = max(edge_weights)

edge_widths = [
    1.5 + 4.5 * (value - min_lift) / (max_lift - min_lift)
    if max_lift > min_lift else 3
    for value in edge_weights
]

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
    width=edge_widths,
    alpha=0.45
)

nx.draw_networkx_nodes(
    small_G,
    pos,
    node_size=node_sizes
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
print("Node size: Based on product popularity")
print("Edge thickness: Based on Lift")
print("File: outputs/graphs/product_network_readable.png")
