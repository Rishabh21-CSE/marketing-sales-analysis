# Problem Statement:
# To evaluate the performance of different product categories by aggregating 
# total sales revenue and representing it through a bar chart. Furthermore, 
# to analyze the proportion of each category in the dataset using a pie chart 
# for better understanding of category distribution.

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("marketing_sales_dataset.csv")

category_sales = df.groupby('product_category')['sales_revenue_usd'].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))

bars = plt.bar(category_sales.index, category_sales.values)

# Value labels
for bar in bars:
    y = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, y, int(y), ha='center', fontsize=8)

plt.xticks(rotation=45)

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.show()

df['product_category'].value_counts().plot(kind='pie')
plt.title("Category Distribution")
plt.show()