# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 1
# Question Number: 1.3 - Immutable Student Gradebook Analytics


def get_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 65:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"


def read_marks(subject_no):
    """Read marks of one subject (0 to 100) with validation."""
    while True:
        try:
            m = int(input("  Marks of subject " + str(subject_no) + " (out of 100): "))
            if 0 <= m <= 100:
                return m
            print("  Marks must be between 0 and 100.")
        except ValueError:
            print("  Please enter a number.")


n = int(input("Enter number of students: "))

# students is a tuple of tuples: (roll_no, name, (m1, m2, m3, m4))
students = ()
for i in range(n):
    print("\nStudent", i + 1)
    roll_no = int(input("  Roll no: "))
    name = input("  Name: ")
    marks = ()
    for j in range(1, 5):
        marks = marks + (read_marks(j),)
    students = students + ((roll_no, name, marks),)

# results tuple: (roll_no, name, total, percentage, grade)
results = ()
subject_totals = [0, 0, 0, 0]
pass_all_count = 0

for roll_no, name, marks in students:      # tuple unpacking
    m1, m2, m3, m4 = marks                 # unpacking the inner tuple
    total = m1 + m2 + m3 + m4
    percentage = total / 4
    grade = get_grade(percentage)
    results = results + ((roll_no, name, total, percentage, grade),)

    for k in range(4):
        subject_totals[k] += marks[k]

    # pass in all subjects means every subject marks >= 40
    if m1 >= 40 and m2 >= 40 and m3 >= 40 and m4 >= 40:
        pass_all_count += 1

# ----- Report -----
print("\n" + "=" * 60)
print(f"{'Roll':<6}{'Name':<15}{'Total':<8}{'Percent':<10}{'Grade':<6}")
print("-" * 60)
for roll_no, name, total, percentage, grade in results:
    print(f"{roll_no:<6}{name:<15}{total:<8}{percentage:<10.2f}{grade:<6}")
print("=" * 60)

topper = results[0]
lowest = results[0]
for r in results:
    if r[3] > topper[3]:
        topper = r
    if r[3] < lowest[3]:
        lowest = r

print("Class Topper  :", topper[1], "with", f"{topper[3]:.2f}%")
print("Lowest Scorer :", lowest[1], "with", f"{lowest[3]:.2f}%")

print("\nSubject-wise averages:")
for k in range(4):
    print(f"  Subject {k + 1}: {subject_totals[k] / n:.2f}")

print("\nStudents passing all subjects:", pass_all_count)

# ranked tuple of names sorted by percentage (highest first)
ranked = sorted(results, key=lambda r: r[3], reverse=True)
ranked_names = tuple(r[1] for r in ranked)

print("\nRank list (tuple of names):", ranked_names)
for position, r in enumerate(ranked, start=1):
    print(f"  Rank {position}: {r[1]:<15} {r[3]:.2f}%")
