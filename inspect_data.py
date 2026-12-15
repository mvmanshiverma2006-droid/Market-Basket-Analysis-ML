import pandas as pd

file_path = "data/raw/online_retail_II.xlsx"

sheets = pd.read_excel(file_path, sheet_name=None)

for name, df in sheets.items():
    print("\nSHEET:", name)
    print("Total Rows:", len(df))
    print("Total Columns:", len(df.columns))
    print("Missing Values:")
    print(df.isnull().sum())
    print("Duplicate Rows:", df.duplicated().sum())
    print("-" * 50)