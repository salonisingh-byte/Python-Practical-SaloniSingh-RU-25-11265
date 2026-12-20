# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 4
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV to JSON, XML & HTML)

import os
import csv
import json
import xml.etree.ElementTree as ET

# make sure files are created in the same folder as this program
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ---------- Step 1: create students.csv ----------
rows = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 78, "Pass"],
    [2, "Diya", "CSE", 85, "Pass"],
    [3, "Kabir", "ECE", 55, "Pass"],
    [4, "Meera", "ECE", 35, "Fail"],
    [5, "Rahul", "ME", 62, "Pass"],
    [6, "Sneha", "CSE", 91, "Pass"],
    [7, "Vikram", "ME", 38, "Fail"],
    [8, "Anjali", "ECE", 70, "Pass"],
    [9, "Karan", "ME", 48, "Pass"],
    [10, "Pooja", "CSE", 66, "Pass"],
    [11, "Aditya", "ECE", 44, "Pass"],
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)
print("students.csv created.")

# ---------- Step 2: read the CSV ----------
students = []
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        students.append(row)

# ---------- Step 3: summary statistics ----------
scores = [s["Score"] for s in students]
print("\nTotal records:", len(students))
print("Mean score   :", round(sum(scores) / len(scores), 2))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))

# count and average per branch
branch_data = {}
for s in students:
    branch = s["Branch"]
    if branch not in branch_data:
        branch_data[branch] = []
    branch_data[branch].append(s["Score"])

print("\nBranch-wise summary:")
for branch, marks in branch_data.items():
    print(" ", branch, "-> count:", len(marks), ", average:", round(sum(marks) / len(marks), 2))

# ---------- Step 4: filter records (score >= 60) ----------
threshold = 60
filtered = [s for s in students if s["Score"] >= threshold]
print("\nStudents with score >=", threshold, ":", len(filtered))

# ---------- Step 5a: export to JSON ----------
with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)
print("students.json created.")

# ---------- Step 5b: export to XML ----------
root = ET.Element("students")
for s in filtered:
    student = ET.SubElement(root, "student", id=str(s["ID"]))
    ET.SubElement(student, "name").text = s["Name"]
    ET.SubElement(student, "branch").text = s["Branch"]
    ET.SubElement(student, "score").text = str(s["Score"])
    ET.SubElement(student, "status").text = s["Status"]

tree = ET.ElementTree(root)
ET.indent(tree)         # makes the XML file neat
tree.write("students.xml", encoding="utf-8", xml_declaration=True)
print("students.xml created.")

# ---------- Step 5c: export to HTML table ----------
html = "<html>\n<head>\n<title>Student Report</title>\n<style>\n"
html += "table { border-collapse: collapse; width: 60%; font-family: Arial; }\n"
html += "th, td { border: 1px solid #333; padding: 8px; text-align: center; }\n"
html += "th { background-color: #2c3e50; color: white; }\n"
html += "tr:nth-child(even) { background-color: #f2f2f2; }\n"
html += "</style>\n</head>\n<body>\n"
html += "<h2>Students with Score &gt;= " + str(threshold) + "</h2>\n"
html += "<table>\n<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>\n"
for s in filtered:
    html += "<tr><td>" + str(s["ID"]) + "</td><td>" + s["Name"] + "</td><td>" + s["Branch"]
    html += "</td><td>" + str(s["Score"]) + "</td><td>" + s["Status"] + "</td></tr>\n"
html += "</table>\n</body>\n</html>"

with open("students.html", "w") as f:
    f.write(html)
print("students.html created.")
