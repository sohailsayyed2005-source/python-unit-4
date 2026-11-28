"""Unit 4 - Q1: Exception handling examples."""

try:
    numerator = float(input("Enter numerator: "))
    denominator = float(input("Enter denominator: "))
    result = numerator / denominator
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Please enter valid numbers.")
else:
    print("Division result:", result)
finally:
    print("Division operation completed.")

values = [10, 20, 30]
try:
    index = int(input("\nEnter list index (0 to 2): "))
    print("Selected value:", values[index])
except ValueError:
    print("Error: Index must be an integer.")
except IndexError:
    print("Error: List index is out of range.")
finally:
    print("List access operation completed.")

try:
    age = int(input("\nEnter your age: "))
    if age < 18:
        raise ValueError("Age must be 18 or above.")
except ValueError as error:
    print("Age validation:", error)
else:
    print("Age accepted.")
