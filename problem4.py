# Problem Statement:
# To evaluate how sales revenue impacts profit by calculating profit from 
# available expense variables and visualizing the relationship using a scatter plot. 
# Additionally, to analyze the distribution of sales revenue using a histogram 
# for identifying trends and variations in the data.

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("marketing_sales_dataset.csv")

# -------------------------------
# Create Profit Column
# -------------------------------
df['profit'] = df['sales_revenue_usd'] - (
    df['marketing_budget_usd'] +
    df['ad_spend_online_usd'] +
    df['ad_spend_offline_usd']
)

# -------------------------------
# Scatter Plot
# -------------------------------
plt.figure(figsize=(8,5))

plt.scatter(df['sales_revenue_usd'], df['profit'], alpha=0.5)

plt.title("Sales Revenue vs Profit")
plt.xlabel("Sales Revenue (USD)")
plt.ylabel("Profit (USD)")

plt.grid()

plt.show()

plt.hist(df['sales_revenue_usd'])
plt.title("Sales Distribution Check")
plt.show()