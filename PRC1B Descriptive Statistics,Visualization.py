
# Practical No. 1(B)
# Descriptive Statistics and Visualization

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the CSV dataset
df = pd.read_csv("data.csv")

# Correct column names
df.columns = df.columns.str.strip().str.lower()

# Display descriptive statistics
print("Descriptive Summary Statistics:")
print(df.describe())

# Identify features and target variable
print("\nFeature Variable: Age")
print("Target Variable: Salary")

# 1. Histogram - Distribution of Age
sns.histplot(df['age'].dropna(), kde=True)
plt.title("Distribution of Age")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# 2. Boxplot - Salary Distribution
sns.boxplot(x=df['salary'].dropna())
plt.title("Salary Boxplot")
plt.xlabel("Salary")
plt.show()

# 3. Scatter Plot - Age vs Salary
sns.scatterplot(data=df, x='age', y='salary')
plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()
