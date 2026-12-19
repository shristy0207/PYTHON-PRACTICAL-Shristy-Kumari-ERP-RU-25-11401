
# Name:
# Roll No:
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

# Creating CSV file
students = [
    [1, "Rahul", "CSE", 85, "Pass"],
    [2, "Aman", "ECE", 72, "Pass"],
    [3, "Priya", "CSE", 91, "Pass"],
    [4, "Ravi", "ME", 58, "Fail"],
    [5, "Neha", "ECE", 77, "Pass"],
    [6, "Karan", "CSE", 66, "Pass"],
    [7, "Anjali", "ME", 82, "Pass"],
    [8, "Riya", "ECE", 49, "Fail"],
    [9, "Amit", "CSE", 88, "Pass"],
    [10, "Sneha", "ME", 74, "Pass"]
]

fields = ["ID", "Name", "Branch", "Score", "Status"]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(fields)
    writer.writerows(students)

# Reading CSV file
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    data = list(reader)

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = int(row["Score"])

# Statistical calculations
scores = [row["Score"] for row in data]

print("Total Students:", len(scores))
print("Average Score:", mean(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

# Group-wise count
print("\nBranch-wise Count:")

for branch in set(row["Branch"] for row in data):
    count = sum(row["Branch"] == branch for row in data)
    print(branch, ":", count)

# Filtering records
filtered = [row for row in data if row["Score"] >= 60]

# Export to JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export to XML
root = ET.Element("Students")

for row in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8",
           xml_declaration=True)

# Export to HTML
html = """
<html>
<head>
<title>Student Report</title>
<style>
table {
    border-collapse: collapse;
    width: 80%;
}
th, td {
    border: 1px solid black;
    padding: 10px;
}
th {
    background-color: lightblue;
}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for row in filtered:
    html += "<tr>"
    for field in fields:
        html += f"<td>{row[field]}</td>"
    html += "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as file:
    file.write(html)

print("\nFiltered Students:", len(filtered))
print("CSV file created.")
print("JSON file created.")
print("XML file created.")
print("HTML file created.")
