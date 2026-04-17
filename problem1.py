# Problem Statement:
# Detect and remove outliers in sales revenue using IQR and visualize the results using boxplots.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("marketing_sales_dataset.csv")

data = df.copy()

# -------------------------------
# Basic Info
# -------------------------------
print(data.head())
print(data.info())
print(data.describe())

print("Missing Values:\n", data.isnull().sum())

# -------------------------------
# Select Column (Revenue)
# -------------------------------
col = 'sales_revenue_usd'

# -------------------------------
# IQR Method for Outliers
# -------------------------------
Q1 = data[col].quantile(0.25)
Q3 = data[col].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

# Remove outliers
data_clean = data[(data[col] >= lower) & (data[col] <= upper)]

# -------------------------------
# Plot (Before vs After)
# -------------------------------
plt.figure(figsize=(12,5))

# Before
plt.subplot(1,2,1)
sns.boxplot(y=data[col])
plt.title("Before Outlier Removal")

# After
plt.subplot(1,2,2)
sns.boxplot(y=data_clean[col])
plt.title("After Outlier Removal")

plt.suptitle("Outlier Detection and Removal using IQR")

plt.tight_layout()
plt.show()