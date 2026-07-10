import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Load Dataset
df = pd.read_csv(r"C:\Users\Pooja\OneDrive\Desktop\WebScraping_Project\books.csv")

# Count ratings
rating_order = ["One", "Two", "Three", "Four", "Five"]
rating_counts = df["Rating"].value_counts().reindex(rating_order)

# Create Figure
fig = plt.figure(figsize=(12,8))
ax = fig.add_subplot(111, projection='3d')

# X positions
x = range(len(rating_order))
y = [0] * len(rating_order)
z = [0] * len(rating_order)

dx = [0.6] * len(rating_order)
dy = [0.6] * len(rating_order)
dz = rating_counts.values

# Different colors
colors = [
    "#FF4E50",
    "#FC913A",
    "#F9D423",
    "#5BC0EB",
    "#6A4C93"
]

# Draw 3D columns
ax.bar3d(x, y, z, dx, dy, dz,
         color=colors,
         shade=True)

# Axis Labels
ax.set_xticks([i + 0.3 for i in x])
ax.set_xticklabels(rating_order, fontsize=12)

ax.set_yticks([])

ax.set_zlabel("Number of Books", fontsize=12)
ax.set_xlabel("Rating", fontsize=12)

plt.title("3D Clustered Column Chart - Book Ratings",
          fontsize=18,
          fontweight="bold")

plt.tight_layout()
plt.show()