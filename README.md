# Customer Churn Analysis

A Python-based customer churn analysis project that explores banking customer behavior, identifies churn patterns, and generates business-focused insights using data analysis and visualization.

## 📊 Project Overview

Customer churn is an important business problem for banks and other customer-focused organizations. Losing existing customers can negatively impact revenue, customer lifetime value, and long-term business growth.

This project analyzes banking customer data to understand customer churn patterns and identify customer segments associated with higher churn rates.

The analysis uses Python to perform data preparation, exploratory data analysis, churn-rate analysis, and data visualization.

## 🎯 Objectives

- Analyze overall customer churn
- Compare churned and retained customers
- Identify customer segments with higher churn rates
- Analyze churn across different age groups
- Compare churn rates by gender
- Explore the relationship between number of products and churn
- Analyze churn across credit score groups
- Generate business-oriented insights
- Support data-driven customer retention strategies

## 🛠️ Tech Stack

- **Python** — Data analysis and programming
- **Pandas** — Data manipulation and analysis
- **NumPy** — Numerical operations
- **Matplotlib** — Data visualization
- **Seaborn** — Statistical visualization
- **Jupyter Notebook** — Interactive analysis
- **CSV** — Dataset format

## 🔍 Analysis Process

The project follows a structured data analysis workflow:

### 1. Data Loading
- Load the banking customer churn dataset
- Inspect the available records and variables

### 2. Data Understanding
- Examine dataset structure and data types
- Review descriptive statistics
- Check data quality
- Inspect customer and account-related attributes

### 3. Data Cleaning
- Check for missing values
- Check for duplicate records
- Prepare variables for analysis
- Ensure the dataset is suitable for exploratory analysis

### 4. Exploratory Data Analysis
- Analyze overall customer churn
- Compare churned and retained customers
- Explore customer demographics
- Analyze account-related characteristics
- Calculate churn rates across customer segments

### 5. Data Visualization
The analysis uses visualizations to identify and communicate important churn patterns.

### 6. Business Insights
The findings are interpreted from a business perspective to identify customer groups that may require further investigation and retention efforts.

## 📈 Key Analysis

### Customer Churn Distribution

The analysis compares customers who stayed with the bank against customers who churned.

![Customer Churn Distribution](results/churn_distribution.png)

### Churn Rate by Age Group

Churn rates are compared across different age groups to identify segments with relatively higher customer attrition.

![Churn Rate by Age Group](results/churn_by_age_group.png)

### Churn Rate by Gender

The analysis compares churn rates between female and male customers.

![Churn Rate by Gender](results/churn_by_gender.png)

### Churn Rate by Number of Products

The analysis examines how churn rates vary based on the number of products held by customers.

![Churn Rate by Products](results/churn_by_products.png)

### Churn Rate by Credit Score

Churn rates are compared across different credit score groups.

![Churn Rate by Credit Score](results/churn_by_credit_score.png)

## 💡 Business Value

The analysis can help organizations:

- Identify customer segments with higher churn
- Understand customer churn patterns
- Prioritize customer retention efforts
- Improve customer engagement strategies
- Support data-driven decision-making
- Investigate potential factors associated with customer attrition

## 📁 Project Structure

```text
Customer-Churn-Analysis/
│
├── data/
│   └── Bank_Churn.csv
│
├── results/
│   ├── README.md
│   ├── churn_distribution.png
│   ├── churn_by_age_group.png
│   ├── churn_by_gender.png
│   ├── churn_by_products.png
│   └── churn_by_credit_score.png
│
├── Customer_Churn_Analysis.ipynb
├── customer_churn_analysis.py
├── requirements.txt
├── .gitignore
└── README.md


## 📊 Key Findings

The analysis identified several patterns in customer churn:

- Customers in older age groups showed significantly higher churn rates.
- Female customers had a higher churn rate than male customers in the analyzed dataset.
- Customers with 3 or 4 products showed substantially higher churn rates.
- Customers with lower credit scores showed comparatively higher churn rates.
- The overall analysis highlights specific customer segments that may require targeted retention strategies.

## 📌 Conclusion

This project demonstrates how Python-based exploratory data analysis can be used to understand customer churn and identify high-risk customer segments.

The findings can help businesses develop targeted customer retention strategies and make more informed, data-driven decisions.
