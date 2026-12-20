# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

import os
from datetime import datetime

# make sure files are created in the same folder as this program
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ---------- Step 1: create server.log (write mode) ----------
entries = [
    ("INFO", "Server started successfully"),
    ("INFO", "User login successful"),
    ("WARNING", "Disk usage is high"),
    ("INFO", "Request processed successfully"),
    ("ERROR", "Database connection failed"),
    ("INFO", "User logout successful"),
    ("WARNING", "Response time is slow"),
    ("ERROR", "File not found"),
]

with open("server.log", "w") as f:
    minute = 0
    for round_no in range(3):                    # 3 rounds x 8 entries = 24 lines
        for level, message in entries:
            time_text = "2026-12-20 10:" + str(minute).zfill(2) + ":00"
            f.write(time_text + " " + level + " " + message + "\n")
            minute += 2
print("server.log created.")

# ---------- Step 2: read and analyze (read mode) ----------
with open("server.log", "r") as f:
    lines = f.readlines()

total_lines = len(lines)
total_words = 0
total_chars = 0
levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_count = {}

for line in lines:
    total_chars += len(line)
    total_words += len(line.split())

    # line format: date time LEVEL message
    parts = line.strip().split(" ", 3)
    level = parts[2]
    message = parts[3]
    levels[level] += 1

    for word in message.lower().split():
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

# top 5 most frequent words
top5 = sorted(word_count.items(), key=lambda item: item[1], reverse=True)[:5]

# ---------- Step 3: write report.txt (write mode) ----------
with open("report.txt", "w") as f:
    f.write("===== SERVER LOG REPORT =====\n")
    f.write("Total lines      : " + str(total_lines) + "\n")
    f.write("Total words      : " + str(total_words) + "\n")
    f.write("Total characters : " + str(total_chars) + "\n\n")
    f.write("Severity count:\n")
    for level, count in levels.items():
        f.write("  " + level + " : " + str(count) + "\n")
    f.write("\nTop 5 most frequent words (from messages):\n")
    for word, count in top5:
        f.write("  " + word + " -> " + str(count) + "\n")
print("report.txt created.")

# ---------- Step 4: append to audit.txt (append mode) ----------
with open("audit.txt", "a") as f:
    f.write("Report generated at " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")
print("audit.txt updated.")

# show the report on screen
with open("report.txt", "r") as f:
    print("\n" + f.read())
