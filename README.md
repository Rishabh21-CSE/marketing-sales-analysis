# 📊 Marketing Sales Data Analysis Project

## 📌 Project Overview

This project focuses on analyzing a marketing sales dataset to extract meaningful insights using data analysis and visualization techniques. The goal is to understand sales patterns, identify trends, detect outliers, and analyze relationships between different variables.

The dataset is sourced from Kaggle and contains various features related to marketing, customer behavior, and sales performance. ([Kaggle][1])

---

## 🔗 Dataset

* Source: Kaggle
* Link: https://www.kaggle.com/datasets/abdelfattahibrahim/marketing-sales-dataset

---

## 🎯 Objectives

* Perform data cleaning and preprocessing
* Handle missing values and outliers
* Analyze sales revenue distribution
* Study category-wise performance
* Understand relationship between revenue and profit
* Identify time-based trends (yearly & monthly)
* Build insights for business decision-making

---

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib
* Seaborn

---

## 📂 Project Structure

```
python_project/
│
├── problem1.py   # Outlier detection using IQR
├── problem2.py   # Sales distribution visualization
├── problem3.py   # Category-wise analysis
├── problem4.py   # Sales vs Profit analysis
├── problem5.py   # Time series analysis
├── marketing_sales_dataset.csv
├── README.md
```

---

## 📊 Key Analysis Performed

### 1. Outlier Detection

* Used IQR method to detect and remove outliers
* Visualized using boxplots (before & after cleaning)

### 2. Sales Distribution

* Histogram and boxplot used
* Handled missing values using mean imputation

### 3. Category-wise Analysis

* Aggregated sales by product category
* Visualized using bar chart and pie chart

### 4. Sales vs Profit Analysis

* Created profit column from revenue and expenses
* Used scatter plot to analyze relationship

### 5. Time Series Analysis

* Extracted year and month from date
* Visualized trends using line and bar charts

---

## 📈 Insights

* Sales distribution shows variation and presence of outliers
* Certain product categories contribute more to revenue
* Higher sales generally lead to higher profit
* Seasonal trends observed in monthly sales

---

## 🧾 Conclusion

This project demonstrates how data analysis techniques can be used to extract valuable insights from marketing and sales data. It highlights the importance of data cleaning, visualization, and trend analysis in decision-making.

---

## 👨‍💻 Author

Rishabh Mishra

---

[1]: https://www.kaggle.com/datasets?topic=trendingDataset&utm_source=chatgpt.com "Find Open Datasets and Machine Learning Projects"
