
# Name: Dhananjay Kumar
# Roll Number: RU-25-10457
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean

# Create CSV Dataset
students = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Rahul", "IT", 75, "Pass"],
    [3, "Priya", "CSE", 90, "Pass"],
    [4, "Rohan", "ECE", 65, "Pass"],
    [5, "Neha", "IT", 92, "Pass"],
    [6, "Ankit", "CSE", 45, "Fail"],
    [7, "Pooja", "ECE", 88, "Pass"],
    [8, "Karan", "IT", 55, "Pass"],
    [9, "Simran", "CSE", 78, "Pass"],
    [10, "Vikas", "ECE", 95, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

# Read CSV File
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
        records.append(row)

# Calculate Statistics
scores = [r["Score"] for r in records]

print("Total Students:", len(records))
print("Average Score:", mean(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

groups = defaultdict(list)

for record in records:
    groups[record["Branch"]].append(record["Score"])

print("\nBranch Wise Statistics:")

for branch, marks in groups.items():
    print(branch, "Average:", mean(marks),
          "Count:", len(marks))

# Filter Records with Score >= 60
filtered = [r for r in records if r["Score"] >= 60]

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export XML
root = ET.Element("Students")

for record in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in record.items():
        element = ET.SubElement(student, key)
        element.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write("students.xml", encoding="utf-8",
           xml_declaration=True)

# Export HTML
with open("students.html", "w") as file:
    file.write("""
    <html>
    <head>
    <title>Student Report</title>
    <style>
    body {font-family: Arial; margin: 30px;}
    table {border-collapse: collapse; width: 80%;}
    th, td {border: 1px solid black; padding: 10px;}
    th {background-color: lightblue;}
    </style>
    </head>
    <body>
    <h2>Student Performance Report</h2>
    <table>
    <tr><th>ID</th><th>Name</th>
    <th>Branch</th><th>Score</th><th>Status</th></tr>
    """)

    for r in filtered:
        file.write(
            f"<tr><td>{r['ID']}</td>"
            f"<td>{r['Name']}</td>"
            f"<td>{r['Branch']}</td>"
            f"<td>{r['Score']}</td>"
            f"<td>{r['Status']}</td></tr>"
        )

    file.write("</table></body></html>")

print("\nETL Pipeline Completed!")
print("Generated Files:")
print("1. students.csv")
print("2. students.json")
print("3. students.xml")
print("4. students.html")
