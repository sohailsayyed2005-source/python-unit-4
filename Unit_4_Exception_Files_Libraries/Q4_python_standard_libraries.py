"""Unit 4 - Q4: math, random and datetime standard libraries."""

import math
import random
from datetime import datetime, date

number = int(input("Enter a non-negative integer for math operations: "))
print("\n--- math module ---")
print("Square root:", math.sqrt(number))
print("Factorial:", math.factorial(number))
print("Power (number ** 2):", math.pow(number, 2))
print("Ceiling of number / 3:", math.ceil(number / 3))
print("Floor of number / 3:", math.floor(number / 3))

print("\n--- random module ---")
print("Random integer from 1 to 100:", random.randint(1, 100))
items = ["Python", "Java", "C", "C++"]
print("Random list element:", random.choice(items))
random.shuffle(items)
print("Shuffled list:", items)

print("\n--- datetime module ---")
now = datetime.now()
print("Current date and time:", now)
print("Day:", now.day)
print("Month:", now.month)
print("Year:", now.year)

first_date = date.fromisoformat(input("Enter first date (YYYY-MM-DD): "))
second_date = date.fromisoformat(input("Enter second date (YYYY-MM-DD): "))
print("Difference between dates:", abs((second_date - first_date).days), "days")
