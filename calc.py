"""
Simple Calculator Program
========================
A command-line calculator that performs basic arithmetic operations.

Author: Development Team
Version: 1.0
Date: February 2026
"""

def add(a, b):
    """
    Add two numbers together.
    
    Args:
        a (float): First number
        b (float): Second number
    
    Returns:
        float: Sum of a and b
    """
    return a + b


def subtract(a, b):
    """
    Subtract second number from first number.
    
    Args:
        a (float): First number
        b (float): Second number
    
    Returns:
        float: Difference of a and b
    """
    return a - b


def multiply(a, b):
    """
    Multiply two numbers.
    
    Args:
        a (float): First number
        b (float): Second number
    
    Returns:
        float: Product of a and b
    """
    return a * b


def divide(a, b):
    """
    Divide first number by second number.
    
    Args:
        a (float): Numerator
        b (float): Denominator
    
    Returns:
        float: Quotient of a and b
    
    Raises:
        ZeroDivisionError: If b is zero
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return a / b


def get_number_input(prompt):
    """
    Get a valid number from user input.
    
    Args:
        prompt (str): Message to display to user
    
    Returns:
        float: Valid number from user
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_operator_input():
    """
    Get a valid operator from user input.
    
    Returns:
        str: Valid operator (+, -, *, /)
    """
    valid_operators = ['+', '-', '*', '/']
    while True:
        operator = input("Enter operator (+, -, *, /): ").strip()
        if operator in valid_operators:
            return operator
        print(f"Invalid operator! Please choose from: {', '.join(valid_operators)}")


def calculate(num1, num2, operator):
    """
    Perform calculation based on operator.
    
    Args:
        num1 (float): First number
        num2 (float): Second number
        operator (str): Arithmetic operator
    
    Returns:
        float: Result of calculation
    
    Raises:
        ZeroDivisionError: If dividing by zero
    """
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide
    }
    
    return operations[operator](num1, num2)


def display_result(num1, num2, operator, result):
    """
    Display the calculation result in a formatted way.
    
    Args:
        num1 (float): First number
        num2 (float): Second number
        operator (str): Arithmetic operator
        result (float): Calculation result
    """
    print("\n" + "="*40)
    print(f"Result: {num1} {operator} {num2} = {result}")
    print("="*40 + "\n")


def main():
    """
    Main program loop for the calculator.
    """
    print("\n" + "="*40)
    print("     SIMPLE CALCULATOR")
    print("="*40)
    print("\nWelcome! This calculator supports:")
    print("  + Addition")
    print("  - Subtraction")
    print("  * Multiplication")
    print("  / Division")
    print("="*40 + "\n")
    
    while True:
        try:
            # Get user input
            num1 = get_number_input("Enter first number: ")
            operator = get_operator_input()
            num2 = get_number_input("Enter second number: ")
            
            # Perform calculation
            result = calculate(num1, num2, operator)
            
            # Display result
            display_result(num1, num2, operator, result)
            
        except ZeroDivisionError as e:
            print(f"\nError: {e}\n")
        except KeyboardInterrupt:
            print("\n\nCalculator interrupted by user.")
            break
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}\n")
        
        # Ask if user wants to continue
        continue_choice = input("Perform another calculation? (y/n): ").strip().lower()
        if continue_choice != 'y':
            print("\nThank you for using Simple Calculator. Goodbye!")
            break


if __name__ == "__main__":
    main()