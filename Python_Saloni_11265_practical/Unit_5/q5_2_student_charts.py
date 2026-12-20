# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 5
# Question Number: 5.2 - Multi-Chart Student Performance Report

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# make sure files are created in the same folder as this program
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ---------- Step 1: create data of 22 students and 5 subjects ----------
np.random.seed(42)      # same random numbers every time
names = ["Aarav", "Diya", "Kabir", "Meera", "Rahul", "Sneha", "Vikram", "Anjali",
         "Karan", "Pooja", "Aditya", "Isha", "Rohan", "Priya", "Nikhil", "Kavya",
         "Manish", "Tanvi", "Arjun", "Riya", "Siddharth", "Naina"]
subjects = ["Python", "Maths", "Physics", "English", "Chemistry"]

marks = np.random.randint(40, 100, size=(len(names), len(subjects)))
df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Name", names)

# ---------- Step 2: calculations ----------
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5


def get_grade(p):
    if p >= 75:
        return "A"
    elif p >= 65:
        return "B"
    elif p >= 55:
        return "C"
    elif p >= 45:
        return "D"
    else:
        return "F"


df["Grade"] = df["Percentage"].apply(get_grade)

subject_avg = df[subjects].mean()
print(df)
print("\nSubject averages:")
print(subject_avg.round(2))

grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
grade_counts = grade_counts[grade_counts > 0]          # remove grades with no students
print("\nGrade distribution:")
print(grade_counts)

df.to_csv("students_data.csv", index=False)

# ---------- Chart (a): Bar chart of subject averages ----------
plt.figure(figsize=(8, 5))
colors = ["#3498db", "#e74c3c", "#2ecc71", "#f39c12", "#9b59b6"]
plt.bar(subjects, subject_avg, color=colors, label="Average marks")
for i, value in enumerate(subject_avg):
    plt.text(i, value + 0.5, str(round(value, 1)), ha="center")     # value labels
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# ---------- Chart (b): Pie chart of grade distribution ----------
plt.figure(figsize=(6, 6))
explode = [0.1] + [0] * (len(grade_counts) - 1)         # explode the top (first) slice
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
        shadow=True, startangle=90)
plt.title("Grade Distribution")
plt.legend(title="Grades", loc="lower right")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# ---------- Chart (c): Histogram of percentages ----------
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentage")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nCharts saved: bar_chart.png, pie_chart.png, histogram.png")
