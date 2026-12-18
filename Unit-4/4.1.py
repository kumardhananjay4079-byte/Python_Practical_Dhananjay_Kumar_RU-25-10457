
# Name: Dhananjay Kumar
# Roll Number: RU-25-10457
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime

# Generate Sample Server Log
logs = [
    "2026-12-01 10:00:00 INFO Server started successfully",
    "2026-12-01 10:05:00 INFO User logged in",
    "2026-12-01 10:10:00 WARNING High memory usage",
    "2026-12-01 10:15:00 ERROR Database connection failed",
    "2026-12-01 10:20:00 INFO Request processed",
    "2026-12-01 10:25:00 INFO User logged out",
    "2026-12-01 10:30:00 WARNING Low disk space",
    "2026-12-01 10:35:00 ERROR File not found",
    "2026-12-01 10:40:00 INFO Server running",
    "2026-12-01 10:45:00 INFO Request processed",
    "2026-12-01 10:50:00 WARNING CPU usage high",
    "2026-12-01 10:55:00 ERROR Network failure",
    "2026-12-01 11:00:00 INFO Backup completed",
    "2026-12-01 11:05:00 INFO User logged in",
    "2026-12-01 11:10:00 ERROR Permission denied",
    "2026-12-01 11:15:00 WARNING Slow response",
    "2026-12-01 11:20:00 INFO Request completed",
    "2026-12-01 11:25:00 INFO Server running",
    "2026-12-01 11:30:00 ERROR Timeout occurred",
    "2026-12-01 11:35:00 INFO System updated"
]

with open("server.log", "w") as file:
    file.write("\n".join(logs))

# Read and Analyze Log File
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1

words = []

for line in lines:
    parts = line.split()
    words.extend(parts[3:])

common_words = Counter(
    word.strip(".,!?").lower() for word in words
)

top_words = common_words.most_common(5)

# Generate Report
with open("report.txt", "w") as file:
    file.write("===== SERVER LOG REPORT =====\n")
    file.write(f"Total Lines: {total_lines}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Characters: {total_characters}\n")

    file.write("\nSeverity Count:\n")

    for level, count in severity.items():
        file.write(f"{level}: {count}\n")

    file.write("\nTop 5 Frequent Words:\n")

    for word, count in top_words:
        file.write(f"{word}: {count}\n")

# Append Audit Log
with open("audit.txt", "a") as file:
    file.write(
        "Program executed at: " +
        datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n"
    )

print("===== LOG ANALYSIS =====")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)
print("Severity:", severity)
print("Top 5 Words:", top_words)

print("\nFiles Generated Successfully!")
print("1. server.log")
print("2. report.txt")
print("3. audit.txt")
