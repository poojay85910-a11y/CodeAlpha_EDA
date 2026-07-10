import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv(r"C:\Users\Pooja\OneDrive\Desktop\WebScraping_Project\books.csv")

# ------------------------------
# Display basic information
# ------------------------------
print("===== First 5 Rows =====")
print(df.head())

print("\n===== Shape =====")
print(df.shape)

print("\n===== Column Names =====")
print(df.columns)

print("\n===== Data Types =====")
print(df.dtypes)

print("\n===== Dataset Information =====")
df.info()

# ------------------------------
# Convert Price column into numbers
# ------------------------------

# Remove the £ symbol if it exists
df["Price"] = df["Price"].astype(str).str.replace("£", "", regex=False)

# Convert Price to numeric
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# ------------------------------
# Check missing values after conversion
# ------------------------------
print("\n===== Missing Values =====")
print(df.isnull().sum())

# ------------------------------
# Remove rows where Price is missing
# ------------------------------
df = df.dropna(subset=["Price"])

# ------------------------------
# Statistical Summary
# ------------------------------
print("\n===== Statistical Summary =====")
print(df.describe())

# ------------------------------
# Duplicate Values
# ------------------------------
print("\n===== Duplicate Rows =====")
print(df.duplicated().sum())

# ------------------------------
# Average Price
# ------------------------------
print("\nAverage Price:")
print(df["Price"].mean())

# ------------------------------
# Highest Price
# ------------------------------
print("\nHighest Price:")
print(df["Price"].max())

# ------------------------------
# Lowest Price
# ------------------------------
print("\nLowest Price:")
print(df["Price"].min())

# ------------------------------
# Rating Count
# ------------------------------
print("\nBooks by Rating:")
print(df["Rating"].value_counts())

# ------------------------------
# Availability Count
# ------------------------------
print("\nAvailability:")
print(df["Availability"].value_counts())

print("\n===== Most Expensive Book =====")
print(df[df["Price"] == df["Price"].max()])

print("\n===== Cheapest Book =====")
print(df[df["Price"] == df["Price"].min()])

print("\n===== Average Price by Rating =====")
print(df.groupby("Rating")["Price"].mean())

print("\n===== Number of Books in Each Rating =====")
print(df["Rating"].value_counts())

print("\n===== Availability =====")
print(df["Availability"].value_counts())