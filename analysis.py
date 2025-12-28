import pandas as pd

# Load dataset
data = pd.read_csv("students.csv")

# Display first 5 rows
print("Student Data:")
print(data.head())

# Basic analysis
print("\nAverage Marks:", data["marks"].mean())
print("Highest Marks:", data["marks"].max())
print("Lowest Marks:", data["marks"].min())

# Group by department
dept_avg = data.groupby("department")["marks"].mean()
print("\nAverage Marks by Department:")
print(dept_avg)

# Top performing students
top_students = data[data["marks"] > 85]
print("\nTop Performing Students:")
print(top_students)
