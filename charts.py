import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
df = pd.read_csv("books.csv", encoding="utf-8")

# Clean the Price column
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .str.strip()
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df = df.dropna(subset=["Price"])

# -------------------------
# Chart 1: Books by Rating
# -------------------------
rating_counts = df["Rating"].value_counts().sort_index()

plt.figure(figsize=(6,4))
rating_counts.plot(kind="bar")
plt.title("Number of Books by Rating")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("rating_chart.png")
plt.show()

# -------------------------
# Chart 2: Price Distribution
# -------------------------
plt.figure(figsize=(7,4))
plt.hist(df["Price"], bins=10)
plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("price_histogram.png")
plt.show()

print("Charts created successfully!")