
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# Load dataset
file_path = BASE_DIR / "student_data.csv"
df = pd.read_csv(file_path)

print("=" * 50)
print("STUDENT PERFORMANCE DATA ANALYSIS")
print("=" * 50)

# Display original data
print("\n1. STUDENT DATA")
print(df.to_string(index=False))

# Check missing values
print("\n2. MISSING VALUES")
print(df.isnull().sum())

missing_count = df.isnull().sum().sum()
print("\nTotal missing values:", missing_count)

# Calculate subject averages
subjects = ["math", "science", "english"]

print("\n3. SUBJECT AVERAGES")
print(df[subjects].mean())

# Handle missing values
df[subjects] = df[subjects].fillna(df[subjects].mean())

# Calculate student average
df["average"] = df[subjects].mean(axis=1).round(2)

# Assign grades
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    elif avg >= 50:
        return "E"
    else:
        return "F"

df["grade"] = df["average"].apply(calculate_grade)

# Performance insights
print("\n4. STUDENT PERFORMANCE")
print(df[["name", "average", "grade"]].to_string(index=False))

topper = df.loc[df["average"].idxmax()]
lowest = df.loc[df["average"].idxmin()]

print("\n5. PERFORMANCE INSIGHTS")
print("Top Performer:", topper["name"])
print("Highest Average:", topper["average"])
print("Lowest Performer:", lowest["name"])
print("Class Average:", round(df["average"].mean(), 2))

# Save processed dataset
df.to_csv(OUTPUT_DIR / "student_results.csv", index=False)

# Chart 1: Student averages
plt.figure(figsize=(10, 5))
plt.bar(df["name"], df["average"])
plt.title("Student Academic Performance")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "student_performance.png")
plt.show()

# Chart 2: Subject averages
plt.figure(figsize=(8, 5))
df[subjects].mean().plot(kind="bar")
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "subject_averages.png")
plt.show()

# Save summary report
with open(OUTPUT_DIR / "analysis_summary.txt", "w") as report:
    report.write("STUDENT PERFORMANCE ANALYSIS\n")
    report.write("=" * 35 + "\n")
    report.write(f"Total Students: {len(df)}\n")
    report.write(f"Missing Values Found: {missing_count}\n")
    report.write(f"Class Average: {df['average'].mean():.2f}\n")
    report.write(f"Top Performer: {topper['name']}\n")
    report.write(f"Lowest Performer: {lowest['name']}\n")

print("\n6. OUTPUT FILES SAVED SUCCESSFULLY!")
print("Check the outputs folder.")
print("\nPROJECT COMPLETED!")
