"""Unit 4 - Q3: File methods and file-related exceptions."""

filename = input("Enter file name to read (example: student.txt): ")

try:
    with open(filename, "r", encoding="utf-8") as file:
        print("File name:", file.name)
        print("File mode:", file.mode)

        print("\nread() output:")
        print(file.read())

        file.seek(0)
        print("\nreadline() output:")
        print(file.readline(), end="")

        file.seek(0)
        print("\nreadlines() output:")
        print(file.readlines())

        print("Current position using tell():", file.tell())
        file.seek(0)
        print("Position after seek(0):", file.tell())
except FileNotFoundError:
    print("Error: The requested file does not exist.")
except PermissionError:
    print("Error: Permission denied while opening the file.")
except OSError as error:
    print("File operation error:", error)
else:
    print("File operations completed successfully.")
finally:
    print("File handling attempt finished.")
