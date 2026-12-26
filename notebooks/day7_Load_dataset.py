import pandas as pd
from pathlib import Path

# Get the project folder
project_path = Path(__file__).resolve().parent.parent

# Dataset location
file_path = project_path / "data" / "developer_activity.csv"

# Load the dataset
df = pd.read_csv(file_path)

# Display dataset
print("CogniStream Dataset Loaded Successfully!")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nNumber of Rows and Columns:")
print(df.shape)