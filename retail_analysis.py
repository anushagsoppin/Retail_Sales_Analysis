import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("data.csv")

print("First Five Records")
print(df.head())

# Total Sales
df["Total_Sales"] = df["Price"] * df["Quantity"]

# Save Cleaned Data
df.to_csv("cleaned_data.csv", index=False)

# Summary
summary = df.describe()

with open("sales_summary.txt","w") as f:
    f.write(str(summary))

print(summary)

# Monthly Sales
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()

monthly = df.groupby("Month")["Total_Sales"].sum()

plt.figure(figsize=(8,5))
monthly.plot(kind="bar", color="skyblue")
plt.title("Monthly Sales")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# Category Sales
category = df.groupby("Category")["Total_Sales"].sum()

plt.figure(figsize=(8,5))
category.plot(kind="bar", color="orange")
plt.title("Sales by Category")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()

# Correlation Heatmap
numeric = df.select_dtypes(include="number")

plt.figure(figsize=(6,5))
sns.heatmap(numeric.corr(), annot=True, cmap="Blues")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nProject Completed Successfully!")

print("""
Generated Files
✔ cleaned_data.csv
✔ sales_summary.txt
✔ monthly_sales.png
✔ category_sales.png
✔ correlation_heatmap.png
""")