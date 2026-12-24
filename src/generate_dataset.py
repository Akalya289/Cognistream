import csv
import random
from datetime import date, timedelta
from pathlib import Path

# Generate repeatable sample data
random.seed(42)

# Save the CSV file inside the data folder
project_folder = Path(__file__).resolve().parent.parent
output_file = project_folder / "data" / "developer_activity.csv"

columns = [
    "Developer_ID",
    "Date",
    "Focus_Time",
    "Break_Time",
    "Task_Switches",
    "Interruptions",
    "Coding_Hours",
    "Cognitive_Load",
    "Productivity_Score"
]

rows = []

start_date = date(2026, 12, 1)

# Generate data for 10 developers over 10 days
for developer in range(1, 11):
    for day in range(10):
        focus_time = random.randint(60, 300)
        break_time = random.randint(15, 90)
        task_switches = random.randint(1, 15)
        interruptions = random.randint(0, 10)

        coding_hours = round(focus_time / 60, 2)

        cognitive_load = min(
            100,
            max(0, 30 + task_switches * 3 + interruptions * 4
                - focus_time // 30)
        )

        productivity_score = min(
            100,
            max(0, 50 + focus_time // 6
                - task_switches * 2 - interruptions)
        )

        rows.append({
            "Developer_ID": f"DEV{developer:03d}",
            "Date": (start_date + timedelta(days=day)).isoformat(),
            "Focus_Time": focus_time,
            "Break_Time": break_time,
            "Task_Switches": task_switches,
            "Interruptions": interruptions,
            "Coding_Hours": coding_hours,
            "Cognitive_Load": cognitive_load,
            "Productivity_Score": productivity_score
        })

with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

print("Dataset generated successfully!")
print("Total records:", len(rows))
print("Saved at:", output_file)