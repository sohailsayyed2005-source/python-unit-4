"""Unit 4 - Q2: Write, read and append student records."""

filename = "student.txt"

# Write mode creates the file or replaces its old contents.
with open(filename, "w", encoding="utf-8") as file:
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    file.write(f"Name: {name}, Roll Number: {roll}\n")

print("\nComplete file contents:")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read())

# Append mode adds a record without deleting existing contents.
with open(filename, "a", encoding="utf-8") as file:
    more_name = input("Enter another student name to append: ")
    more_roll = input("Enter roll number: ")
    file.write(f"Name: {more_name}, Roll Number: {more_roll}\n")

print("\nReading file line by line:")
file = open(filename, "r", encoding="utf-8")
for line in file:
    print(line, end="")
file.close()
print("\nFile closed:", file.closed)
