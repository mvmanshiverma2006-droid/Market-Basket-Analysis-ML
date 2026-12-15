import pandas as pd

print("Loading cleaned dataset...")

df = pd.read_csv(
    "data/processed/cleaned_retail.csv",
    low_memory=False
)

# Filter United Kingdom transactions
df = df[df["Country"] == "United Kingdom"].copy()

# Remove extra spaces from product names
df["Description"] = df["Description"].str.strip()

# Create shopping baskets using Invoice numbers
basket = (
    df.groupby(["Invoice", "Description"])["Quantity"]
    .sum()
    .unstack(fill_value=0)
)

# Convert quantities into binary values
basket = (basket > 0).astype(int)

print("\nShopping Basket Created Successfully!")
print("Total Transactions:", basket.shape[0])
print("Total Products:", basket.shape[1])

print("\nFirst 5 Shopping Baskets:")
print(basket.head())

# Save basket dataset
basket.to_csv("data/processed/shopping_basket.csv")

print("\nBasket saved at: data/processed/shopping_basket.csv")