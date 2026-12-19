
# Name:
# Roll No:
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Creating student dataset
data = {
    "Name": [
        "A", "B", "C", "D", "E",
        "F", "G", "H", "I", "J",
        "K", "L", "M", "N", "O",
        "P", "Q", "R", "S", "T"
    ],

    "Python": [
        78, 85, 90, 67, 56,
        88, 72, 95, 61, 80,
        74, 69, 92, 58, 83,
        76, 87, 64, 91, 70
    ],

    "Java": [
        82, 79, 91, 65, 60,
        84, 75, 93, 66, 78,
        71, 73, 89, 55, 85,
        80, 86, 62, 94, 68
    ],

    "DBMS": [
        75, 88, 86, 70, 59,
        90, 77, 96, 63, 82,
        73, 68, 91, 57, 84,
        79, 89, 65, 92, 72
    ],

    "Math": [
        80, 82, 89, 68, 62,
        86, 74, 92, 65, 81,
        76, 70, 94, 60, 87,
        78, 85, 67, 90, 73
    ],

    "PythonLab": [
        85, 90, 93, 72, 65,
        89, 78, 97, 68, 84,
        77, 71, 95, 62, 88,
        82, 91, 69, 96, 75
    ]
}

df = pd.DataFrame(data)

subjects = [
    "Python", "Java", "DBMS", "Math", "PythonLab"
]

# Calculating total marks
df["Total"] = df[subjects].sum(axis=1)

# Calculating percentage
df["Percentage"] = df["Total"] / 5

# Assigning grades
def calculate_grade(p):

    if p >= 90:
        return "A"

    elif p >= 80:
        return "B"

    elif p >= 70:
        return "C"

    elif p >= 60:
        return "D"

    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Subject averages
averages = df[subjects].mean()

print("--- SUBJECT AVERAGES ---")
print(averages)

print("\n--- STUDENT RESULTS ---")
print(df[["Name", "Total", "Percentage", "Grade"]])

# Grade distribution
grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"],
    fill_value=0
)

# Chart 1: Bar Chart
plt.figure(figsize=(9, 5))

bars = plt.bar(
    subjects,
    averages,
    label="Average Marks"
)

plt.bar_label(bars, fmt="%.1f")

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y")
plt.legend()

plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
plt.figure(figsize=(7, 7))

explode = [
    0.1 if value == grade_counts.max() else 0
    for value in grade_counts
]

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")

plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(9, 5))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Students"
)

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")
plt.legend()

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

print("\nAll Charts Generated Successfully!")
print("1. subject_averages.png")
print("2. grade_distribution.png")
print("3. percentage_histogram.png")
