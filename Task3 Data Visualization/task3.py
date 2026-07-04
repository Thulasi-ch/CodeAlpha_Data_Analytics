import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("books_dataset.csv")

# Count ratings
rating_count = df["Rating"].value_counts()

# Set style
sns.set_style("whitegrid")

# Bar Chart
plt.figure(figsize=(8,5))
sns.barplot(x=rating_count.index, y=rating_count.values)

plt.title("Books by Rating")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.show()

# Pie Chart
plt.figure(figsize=(6,6))
plt.pie(
    rating_count.values,
    labels=rating_count.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Rating Distribution")

plt.show()