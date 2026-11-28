"""Unit 4 - Q5: Arithmetic using command-line arguments.

Run examples:
    python Q5_command_line_arguments.py 12 4 +
    python Q5_command_line_arguments.py 12 4 /
"""

import argparse

parser = argparse.ArgumentParser(description="Perform arithmetic on two numbers.")
parser.add_argument("number1", type=float, help="First number")
parser.add_argument("number2", type=float, help="Second number")
parser.add_argument("operator", choices=["+", "-", "*", "/"], help="Arithmetic operator")
args = parser.parse_args()

if args.operator == "+":
    result = args.number1 + args.number2
elif args.operator == "-":
    result = args.number1 - args.number2
elif args.operator == "*":
    result = args.number1 * args.number2
else:
    if args.number2 == 0:
        parser.error("division by zero is not allowed")
    result = args.number1 / args.number2

print("Result:", result)
