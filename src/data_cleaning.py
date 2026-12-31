import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Libraries imported successfully!")

df = pd.read_excel("data/Online Retail.xlsx")

print("Dataset loaded successfully!")

print(df.head())
print("Shape:", df.shape)
print(df.info())

print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe(include="all"))

missing = df.isnull().sum()
missing = missing[missing > 0]

plt.figure(figsize=(10, 5))

missing.sort_values().plot(
    kind="barh",
    title="Missing Values by Column"
)

plt.xlabel("Number of Missing Values")
plt.ylabel("Columns")
plt.tight_layout()

plt.savefig("outputs/missing_values.png",
bbox_inches="tight")
plt.close()
# plt.show()

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print(df.columns.tolist())

before_duplicates = len(df)

df = df.drop_duplicates()

after_duplicates = len(df)

print("Duplicates removed:",
      before_duplicates - after_duplicates)

df["description"] = (
    df["description"]
    .astype("string")
    .str.strip()
    .str.upper()
)

df["country"] = (
    df["country"]
    .astype("string")
    .str.strip()
    .str.title()
)

df["invoicedate"] = pd.to_datetime(
    df["invoicedate"],
    errors="coerce"
)

df["quantity"] = pd.to_numeric(
    df["quantity"],
    errors="coerce"
)

df["unitprice"] = pd.to_numeric(
    df["unitprice"],
    errors="coerce"
)

df["customerid"] = pd.to_numeric(
    df["customerid"],
    errors="coerce"
)

# Remove rows without essential transaction details
df = df.dropna(
    subset=["invoiceno", "invoicedate",
            "quantity", "unitprice"]
)

# Remove zero quantity and negative prices
df = df[
    (df["quantity"] != 0) &
    (df["unitprice"] >= 0)
].copy()

# Missing customer IDs remain missing
print("Remaining missing values:")
print(df.isnull().sum())

df["total_sales"] = (
    df["quantity"] * df["unitprice"]
)

print(df[["quantity", "unitprice",
          "total_sales"]].head())

df.to_csv(
    "data/cleaned_sales.csv",
    index=False
)

print("Cleaned dataset saved successfully!")         