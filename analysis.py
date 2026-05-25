import pandas as pd

print("====== STUDENT DATA ANALYSIS ======\n")

# Load CSV file
df = pd.read_csv("students.csv")

# Display dataset
print("Original Dataset:\n")
print(df)

# Check missing values
print("\nMissing Values:\n")
print(df.isnull().sum())

# Clean missing values
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())

print("\nDataset After Cleaning:\n")
print(df)

# Filtering students with marks above 80
high_marks = df[df["Marks"] > 80]

print("\nStudents Scoring Above 80:\n")
print(high_marks[["Name", "Marks"]])

# Grouping by department
dept_avg = df.groupby("Department")["Marks"].mean()

print("\nAverage Marks by Department:\n")
print(dept_avg)

# Overall statistics
print("\nOverall Statistics:\n")
print(df.describe())

print("\n====== ANALYSIS COMPLETED ======")