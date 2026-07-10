import pandas as pd

# Read the CSV file
df = pd.read_csv("books.csv", encoding="utf-8")

print("=" * 60)
print("BOOKS DATASET ANALYSIS")
print("=" * 60)

# Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Dataset information
print("\n" + "=" * 60)
print("Dataset Information:")
print(df.info())

# Total books
print("\n" + "=" * 60)
print("Total Number of Books:", len(df))

# Display column names
print("\nColumns in Dataset:")
print(df.columns.tolist())

# Clean Price column
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .str.strip()
)

# Convert Price to float
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Remove rows with invalid prices (if any)
df = df.dropna(subset=["Price"])

# Rating counts
print("\n" + "=" * 60)
print("Books by Rating:")
print(df["Rating"].value_counts())

# Average Price
print("\n" + "=" * 60)
print(f"Average Price: £{df['Price'].mean():.2f}")

# Highest Price
print("\n" + "=" * 60)
print("Most Expensive Book:")
print(df.loc[df["Price"].idxmax()])

# Lowest Price
print("\n" + "=" * 60)
print("Cheapest Book:")
print(df.loc[df["Price"].idxmin()])

# Summary Statistics
print("\n" + "=" * 60)
print("Price Statistics:")
print(df["Price"].describe())

print("\n" + "=" * 60)
print("Analysis Completed Successfully!")