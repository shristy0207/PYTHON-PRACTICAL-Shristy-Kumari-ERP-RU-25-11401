
# Name:
# Roll No:
# Unit: 4
# Question: 4.1

from datetime import datetime
from collections import Counter
import re

# Creating sample log file
messages = [
    "Server started successfully",
    "User logged in",
    "Database connected",
    "Warning disk space is low",
    "Error database connection failed"
]

levels = ["INFO", "WARNING", "ERROR"]

with open("server.log", "w") as file:

    for i in range(20):
        level = levels[i % 3]
        message = messages[i % 5]

        log = (
            f"2026-12-{(i % 28) + 1:02d} "
            f"10:{i:02d}:00 {level} {message}\n"
        )

        file.write(log)

# Reading log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

# Counting words
words = re.findall(r"\b\w+\b", content.lower())

total_lines = len(lines)
total_words = len(words)
total_characters = len(content)

# Counting severity levels
info = sum("INFO" in line for line in lines)
warning = sum("WARNING" in line for line in lines)
error = sum("ERROR" in line for line in lines)

# Top five frequent words
word_count = Counter(words)
top_words = word_count.most_common(5)

# Generating report
report = open("report.txt", "w")

report.write("SERVER LOG ANALYSIS REPORT\n")
report.write("--------------------------\n")

report.write(f"Total Lines: {total_lines}\n")
report.write(f"Total Words: {total_words}\n")
report.write(f"Total Characters: {total_characters}\n")

report.write(f"INFO: {info}\n")
report.write(f"WARNING: {warning}\n")
report.write(f"ERROR: {error}\n")

report.write("\nTop 5 Frequent Words:\n")

for word, count in top_words:
    report.write(f"{word}: {count}\n")

report.close()

# Appending execution timestamp
with open("audit.txt", "a") as file:
    file.write(
        "Executed at: " +
        datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n"
    )

print("SERVER LOG ANALYSIS")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)
print("INFO:", info)
print("WARNING:", warning)
print("ERROR:", error)

print("\nTop 5 Words:")
for word, count in top_words:
    print(word, ":", count)

print("\nFiles created successfully!")
print("server.log")
print("report.txt")
print("audit.txt")
