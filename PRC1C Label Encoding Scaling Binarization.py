
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler, Binarizer

# Load dataset
df = pd.read_csv("data.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Handle missing values before preprocessing
df[['Age', 'SALARY']] = df[['Age', 'SALARY']].fillna(
    df[['Age', 'SALARY']].mean()
)

print("Original Dataset:")
print(df.head())

# 1. Label Encoding
le = LabelEncoder()
df['Gender'] = le.fit_transform(df['Gender'])

# 2. Feature Scaling
scaler = StandardScaler()
df[['Age', 'SALARY']] = scaler.fit_transform(
    df[['Age', 'SALARY']]
)

# 3. Binarization
binarizer = Binarizer(threshold=0)
df['Age_bin'] = binarizer.fit_transform(
    df[['Age']]
).ravel()

# Display final dataset
print("\nAfter Label Encoding, Scaling and Binarization:")
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df[['Age', 'SALARY']].isnull().sum())
