
# Problem Statement:
# To explore and analyze the distribution of sales revenue by handling missing values 
# using mean imputation and visualizing the data using histogram and boxplot. 
# The goal is to understand data patterns, variability, and detect potential outliers.


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("marketing_sales_dataset.csv")

print(df.columns)

# ✅ Correct column
data = df[['sales_revenue_usd']]

# -------------------------------
# Missing Values
# -------------------------------
print("Missing Values:\n", data.isnull().sum())

# Fill missing values with mean
data = data.fillna(data.mean(numeric_only=True))

# -------------------------------
# Visualization
# -------------------------------
plt.figure(figsize=(10,4))

# Histogram
plt.subplot(1,2,1)
plt.hist(data['sales_revenue_usd'], bins=20)
plt.title("Sales Revenue Distribution (Histogram)")
plt.xlabel("Sales Revenue (USD)")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.grid()

# Boxplot
plt.subplot(1,2,2)
plt.boxplot(data['sales_revenue_usd'])
plt.title("Sales Revenue Distribution (Boxplot)")

plt.tight_layout()
plt.show()