import pandas as pd

# Load the dataset
df = pd.read_csv("data/developer_activity.csv")

# Display dataset information
print("Dataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Display dataset shape
print("\nDataset Shape:")
print(df.shape)