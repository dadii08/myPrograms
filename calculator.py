# Simple Calculator Application (beginner-friendly)
# Copy into calculator.py or run in a Python REPL.

import math

def add(a, b):
    # Return the sum of a and b.
    return a + b

def subtract(a, b):
    # Return a minus b.
    return a - b

def multiply(a, b):
    # Return the product of a and b.
    return a * b

def divide(a, b):
    # Return a divided by b. Raises ValueError on division by zero.
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def power(a, b):
    # Return a raised to the power b.
    return a ** b

def sqrt(a):
    # Return the square root of a. Raises ValueError if a < 0.
    if a < 0:
        raise ValueError("Cannot take square root of a negative number.")
    return math.sqrt(a)

def percent(value, total):
    # Return the percentage (value of total * 100).
    if total == 0:
        raise ValueError("Total cannot be zero when calculating percentage.")
    return (value / total) * 100

def get_number(prompt):
    # Helper to convert user input to float. Raises ValueError on bad input.
    val = input(prompt).strip()
    return float(val)

def interactive_menu():
    # Run this to use the calculator interactively in a terminal/console.
    print("\nSimple Calculator - type the number of the operation you want and press Enter.")
    menu = [
        "1) Add",
        "2) Subtract",
        "3) Multiply",
        "4) Divide",
        "5) Power (a^b)",
        "6) Square root",
        "7) Percentage (value of total)",
        "8) Exit"
    ]
    while True:
        print("\n" + "\n".join(menu))
        choice = input("Choose an option (1-8): ").strip()
        try:
            if choice == '1':
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")
                print(f"Result: {add(a,b)}")
            elif choice == '2':
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")
                print(f"Result: {subtract(a,b)}")
            elif choice == '3':
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")
                print(f"Result: {multiply(a,b)}")
            elif choice == '4':
                a = get_number("Enter numerator: ")
                b = get_number("Enter denominator: ")
                print(f"Result: {divide(a,b)}")
            elif choice == '5':
                a = get_number("Enter base (a): ")
                b = get_number("Enter exponent (b): ")
                print(f"Result: {power(a,b)}")
            elif choice == '6':
                a = get_number("Enter number: ")
                print(f"Result: {sqrt(a)}")
            elif choice == '7':
                value = get_number("Enter value: ")
                total = get_number("Enter total: ")
                print(f"Result: {percent(value,total)}%")
            elif choice == '8':
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1-8.")
        except ValueError as e:
            print(f"Input error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    interactive_menu()