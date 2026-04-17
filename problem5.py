# Problem Statement:
# To study the temporal trends in sales revenue by extracting year and month 
# from the date column and aggregating the data accordingly. Line and bar charts 
# are used to visualize yearly growth patterns and monthly variations, helping 
# in identifying trends and seasonality in sales performance.

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("marketing_sales_dataset.csv")

# Convert date column
df['date'] = pd.to_datetime(df['date'])

# Group by year
yearly_sales = df.groupby(df['date'].dt.year)['sales_revenue_usd'].sum()

plt.figure(figsize=(8,5))

plt.plot(yearly_sales.index, yearly_sales.values, marker='o')

# Labels
for x, y in zip(yearly_sales.index, yearly_sales.values):
    plt.text(x, y, str(int(y)), ha='center')

plt.title("Year-wise Sales Revenue Trend")
plt.xlabel("Year")
plt.ylabel("Sales Revenue (USD)")

plt.grid()

plt.show()

df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month

monthly_sales = df.groupby('month')['sales_revenue_usd'].sum()

plt.bar(monthly_sales.index, monthly_sales.values)
plt.title("Monthly Sales")
plt.show()