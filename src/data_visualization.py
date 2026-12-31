import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/cleaned_sales.csv")

sns.set_theme(style="whitegrid")

top_products = (
    df.groupby("description")["quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top 10 Products by Net Quantity Sold")
plt.xlabel("Net Quantity")
plt.ylabel("Product")

plt.tight_layout()
plt.savefig("outputs/top_products.png",bbox_inches="tight")
plt.close()

df["invoicedate"] = pd.to_datetime(df["invoicedate"])

monthly_sales = (
    df.set_index("invoicedate")["total_sales"]
    .resample("ME")
    .sum()
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Net Sales Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("outputs/monthly_sales.png")
plt.close()

country_sales = (
    df.groupby("country")["total_sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=country_sales.values,
    y=country_sales.index
)

plt.title("Top 10 Countries by Net Sales")
plt.xlabel("Net Sales")
plt.ylabel("Country")

plt.tight_layout()
plt.savefig("outputs/country_sales.png")
plt.close()

positive_quantity = df.loc[
    df["quantity"] > 0, "quantity"
]

plt.figure(figsize=(10, 5))

sns.histplot(
    positive_quantity,
    bins=50,
    kde=True
)

plt.title("Distribution of Product Quantity")
plt.xlabel("Quantity")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("outputs/quantity_distribution.png")
plt.close()

plt.figure(figsize=(10, 5))

sns.boxplot(
    x=df["unitprice"]
)

plt.title("Unit Price Outlier Detection")
plt.xlabel("Unit Price")

plt.tight_layout()
plt.savefig("outputs/outlier_detection.png")
plt.close()
