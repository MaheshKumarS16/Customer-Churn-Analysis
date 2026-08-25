# ============================================================
# CUSTOMER CHURN ANALYSIS
# ============================================================

# Import required libraries
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================================
# 1. LOAD DATASET
# ============================================================

# Get the folder containing this Python file
base_path = os.path.dirname(os.path.abspath(__file__))

# Load the dataset from the same folder as this Python file
df = pd.read_csv(os.path.join(base_path, "Bank_Churn.csv"))


# ============================================================
# 2. DATASET OVERVIEW
# ============================================================

print("Dataset Information:")
df.info()

print("\nDescriptive Statistics:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())


# ============================================================
# 3. CUSTOMER CHURN OVERVIEW
# ============================================================

# Customer churn distribution
plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="Exited"
)

plt.title("Customer Churn Distribution")
plt.xlabel("Customer Status")
plt.ylabel("Number of Customers")
plt.xticks([0, 1], ["Stayed", "Churned"])

plt.tight_layout()
plt.show()


# Customer churn percentage
churn_counts = df["Exited"].value_counts().sort_index()

plt.figure(figsize=(7, 7))

plt.pie(
    churn_counts,
    labels=["Stayed", "Churned"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Customer Churn Percentage")

plt.tight_layout()
plt.show()


# ============================================================
# 4. DEMOGRAPHIC ANALYSIS
# ============================================================

# Gender vs Churn
plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="Gender",
    hue="Exited"
)

plt.title("Customer Churn by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.legend(
    title="Customer Status",
    labels=["Stayed", "Churned"]
)

plt.tight_layout()
plt.show()


# Geography vs Churn
plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="Geography",
    hue="Exited"
)

plt.title("Customer Churn by Geography")
plt.xlabel("Geography")
plt.ylabel("Number of Customers")
plt.legend(
    title="Customer Status",
    labels=["Stayed", "Churned"]
)

plt.tight_layout()
plt.show()


# Age distribution by Churn
plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="Age",
    hue="Exited",
    bins=20,
    kde=True
)

plt.title("Age Distribution by Customer Churn")
plt.xlabel("Age")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.show()


# ============================================================
# 5. CUSTOMER BEHAVIOR ANALYSIS
# ============================================================

# Tenure vs Churn
plt.figure(figsize=(7, 5))

sns.boxplot(
    data=df,
    x="Exited",
    y="Tenure"
)

plt.title("Tenure vs Customer Churn")
plt.xlabel("Customer Status")
plt.ylabel("Tenure (Years)")
plt.xticks([0, 1], ["Stayed", "Churned"])

plt.tight_layout()
plt.show()


# Number of Products vs Churn
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="NumOfProducts",
    hue="Exited"
)

plt.title("Customer Churn by Number of Products")
plt.xlabel("Number of Products")
plt.ylabel("Number of Customers")
plt.legend(
    title="Customer Status",
    labels=["Stayed", "Churned"]
)

plt.tight_layout()
plt.show()


# Active Member vs Churn
plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="IsActiveMember",
    hue="Exited"
)

plt.title("Customer Churn by Activity Status")
plt.xlabel("Activity Status")
plt.ylabel("Number of Customers")
plt.xticks(
    [0, 1],
    ["Inactive", "Active"]
)

plt.legend(
    title="Customer Status",
    labels=["Stayed", "Churned"]
)

plt.tight_layout()
plt.show()


# ============================================================
# 6. FINANCIAL ANALYSIS
# ============================================================

# Credit Score vs Churn
plt.figure(figsize=(7, 5))

sns.boxplot(
    data=df,
    x="Exited",
    y="CreditScore"
)

plt.title("Credit Score vs Customer Churn")
plt.xlabel("Customer Status")
plt.ylabel("Credit Score")
plt.xticks([0, 1], ["Stayed", "Churned"])

plt.tight_layout()
plt.show()


# Balance vs Churn
plt.figure(figsize=(7, 5))

sns.boxplot(
    data=df,
    x="Exited",
    y="Balance"
)

plt.title("Account Balance vs Customer Churn")
plt.xlabel("Customer Status")
plt.ylabel("Account Balance")
plt.xticks([0, 1], ["Stayed", "Churned"])

plt.tight_layout()
plt.show()


# Estimated Salary vs Churn
plt.figure(figsize=(7, 5))

sns.boxplot(
    data=df,
    x="Exited",
    y="EstimatedSalary"
)

plt.title("Estimated Salary vs Customer Churn")
plt.xlabel("Customer Status")
plt.ylabel("Estimated Salary")
plt.xticks([0, 1], ["Stayed", "Churned"])

plt.tight_layout()
plt.show()


# ============================================================
# 7. CORRELATION ANALYSIS
# ============================================================

correlation_columns = [
    "CreditScore",
    "Age",
    "Tenure",
    "Balance",
    "NumOfProducts",
    "HasCrCard",
    "IsActiveMember",
    "EstimatedSalary",
    "Exited"
]

correlation_matrix = df[correlation_columns].corr()


# Correlation heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    fmt=".2f",
    cmap="YlGnBu",
    linewidths=0.5
)

plt.title("Correlation Matrix of Customer Attributes")

plt.tight_layout()
plt.show()


# Correlation with Churn
churn_correlation = (
    correlation_matrix["Exited"]
    .drop("Exited")
    .sort_values(ascending=False)
)

print("\nCorrelation with Customer Churn:")
print(churn_correlation.round(2))


# ============================================================
# 8. FINAL CUSTOMER CHURN SUMMARY
# ============================================================

total_customers = len(df)

churned_customers = df["Exited"].sum()

stayed_customers = total_customers - churned_customers

churn_rate = (
    churned_customers / total_customers
) * 100


print("\n========================================")
print("        CUSTOMER CHURN SUMMARY")
print("========================================")

print(f"Total Customers   : {total_customers:,}")
print(f"Stayed Customers  : {stayed_customers:,}")
print(f"Churned Customers : {churned_customers:,}")
print(f"Churn Rate        : {churn_rate:.2f}%")

print("========================================")
print("Analysis completed successfully!")
print("========================================")