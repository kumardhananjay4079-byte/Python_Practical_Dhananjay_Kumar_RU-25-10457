
# Name: Dhananjay Kumar
# Roll Number: RU-25-10457
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Create Student Dataset (20 Students)
data = {
    "Name": [
        "Aman", "Rahul", "Priya", "Rohan", "Neha",
        "Ankit", "Pooja", "Karan", "Simran", "Vikas",
        "Riya", "Arjun", "Sneha", "Raj", "Nisha",
        "Mohit", "Kavya", "Deepak", "Anjali", "Varun"
    ],

    "Python": [
        85, 75, 90, 65, 92, 45, 88, 55, 78, 95,
        82, 70, 91, 60, 84, 73, 89, 68, 96, 77
    ],

    "Java": [
        80, 70, 95, 60, 85, 50, 90, 65, 75, 88,
        79, 72, 93, 62, 86, 74, 91, 67, 94, 76
    ],

    "Math": [
        90, 80, 85, 70, 95, 40, 88, 60, 82, 92,
        84, 73, 89, 65, 87, 76, 93, 69, 96, 78
    ],

    "English": [
        75, 85, 90, 65, 80, 55, 95, 70, 78, 88,
        82, 74, 91, 68, 86, 79, 89, 72, 94, 77
    ],

    "Computer": [
        95, 85, 92, 75, 90, 45, 88, 65, 80, 96,
        87, 76, 94, 70, 89, 78, 93, 72, 98, 83
    ]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Math", "English", "Computer"]

# Calculate Total and Percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Grade Calculation
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("===== STUDENT PERFORMANCE REPORT =====")
print(df)

# Subject Averages
averages = df[subjects].mean()

print("\n===== SUBJECT AVERAGES =====")
print(averages)

# Grade Distribution
grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

# CHART 1: BAR CHART
plt.figure(figsize=(9, 6))

bars = plt.bar(
    averages.index,
    averages.values,
    label="Average Marks"
)

plt.bar_label(bars, fmt="%.1f")

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.show()

# CHART 2: PIE CHART
plt.figure(figsize=(8, 8))

plt.pie(
    grade_counts.values,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=[0.1, 0, 0, 0, 0],
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades")

plt.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.show()

# CHART 3: HISTOGRAM
plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    edgecolor="black",
    label="Student Percentage"
)

plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.show()

# Save Student Report
df.to_csv("student_performance.csv", index=False)

print("\nAll Charts Saved Successfully!")
print("1. bar_chart.png")
print("2. pie_chart.png")
print("3. histogram.png")
print("4. student_performance.csv")
