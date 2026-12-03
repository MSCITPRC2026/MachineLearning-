
import pandas as pd
import numpy as np

# Load the CSV dataset
df = pd.read_csv("data.csv")

# Display original dataset information
print("Original Dataset:")
print(df)

# Handle missing values
df = df.fillna(df.mean(numeric_only=True))

# Correct inconsistent column formatting
df.columns = df.columns.str.strip().str.lower()

# Calculate Q1 and Q3 for numerical columns
numeric_df = df.select_dtypes(include=np.number)

Q1 = numeric_df.quantile(0.25)
Q3 = numeric_df.quantile(0.75)

# Calculate Interquartile Range
IQR = Q3 - Q1

# Remove outliers using IQR method
df_clean = df[
    ~(
        (numeric_df < (Q1 - 1.5 * IQR)) |
        (numeric_df > (Q3 + 1.5 * IQR))
    ).any(axis=1)
]

# Display results
print("\nOriginal Shape:", df.shape)
print("After Cleaning:", df_clean.shape)

print("\nCleaned Dataset:")
print(df_clean)
