import pandas as pd

# Load CSV file
df = pd.read_csv("students.csv")

print("Original Data:")
print(df)

# Cleaning
df = df.drop_duplicates()

# Filtering
high_marks = df[df["Marks"] > 80]

print("\nStudents with Marks > 80:")
print(high_marks)

# Grouping
dept_avg = df.groupby("Department")["Marks"].mean()

print("\nAverage Marks by Department:")
print(dept_avg)

# Insights
print("\nInsights:")
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
print("Average Marks:", df["Marks"].mean())