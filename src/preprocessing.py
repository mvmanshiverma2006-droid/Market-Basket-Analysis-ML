import pandas as pd
import os

# Original Excel dataset
file_path = "data/raw/online_retail_II.xlsx"

print("Loading datasets...")

# Read both sheets
sheets = pd.read_excel(file_path, sheet_name=None)

# Combine both years
df = pd.concat(sheets.values(), ignore_index=True)

print("\nOriginal Dataset Shape:", df.shape)

# Remove missing product descriptions
df.dropna(subset=["Description"], inplace=True)

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Remove cancelled invoices
df = df[~df["Invoice"].astype(str).str.startswith("C")]

# Keep only positive quantities and prices
df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]

# Clean product descriptions
df["Description"] = df["Description"].astype(str).str.strip()

# Reset index
df.reset_index(drop=True, inplace=True)

print("\nCleaning Completed!")
print("Cleaned Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/cleaned_retail.csv"
df.to_csv(output_path, index=False)

print("\nCleaned dataset saved at:", output_path)