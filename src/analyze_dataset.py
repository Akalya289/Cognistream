import pandas as pd

# Load the dataset
df = pd.read_csv("data/developer_activity.csv")

# Display basic statistics
print("Dataset Statistics")
print(df.describe())

# Calculate averages
print("\nAverage Focus Time:", df["Focus_Time"].mean())
print("Average Break Time:", df["Break_Time"].mean())
print("Average Coding Hours:", df["Coding_Hours"].mean())
print("Average Cognitive Load:", df["Cognitive_Load"].mean())
print("Average Productivity Score:", df["Productivity_Score"].mean())