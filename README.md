# Simple Calculator Program

A command-line calculator that performs basic arithmetic operations with comprehensive error handling and user-friendly interface.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Examples](#examples)
- [Code Structure](#code-structure)
- [Error Handling](#error-handling)
- [Contributing](#contributing)

## Features

- **Basic Operations**: Addition, Subtraction, Multiplication, Division
- **Input Validation**: Ensures valid numbers and operators
- **Error Handling**: Comprehensive error handling for division by zero and invalid inputs
- **User-Friendly Interface**: Clear prompts and formatted output
- **Continuous Operation**: Perform multiple calculations without restarting

## Installation

1. Ensure Python 3.6+ is installed on your system
2. Download or copy the `calc.py` file to your desired directory
3. No additional dependencies required

## Usage

### Running the Calculator

```bash
python calc.py
```

### Interactive Mode

Once started, the calculator will guide you through:

1. **Enter first number**: Input any valid number (integer or decimal)
2. **Enter operator**: Choose from +, -, *, /
3. **Enter second number**: Input another valid number
4. **View result**: See the calculation result
5. **Continue?**: Press 'y' to perform another calculation or 'n' to exit

### Keyboard Shortcuts

- **Ctrl+C**: Gracefully exit the calculator at any time

## Examples

### Basic Usage Example

```
========================================
     SIMPLE CALCULATOR
========================================

Welcome! This calculator supports:
  + Addition
  - Subtraction
  * Multiplication
  / Division
========================================

Enter first number: 15
Enter operator (+, -, *, /): *
Enter second number: 3

========================================
Result: 15.0 * 3.0 = 45.0
========================================

Perform another calculation? (y/n): y

Enter first number: 10
Enter operator (+, -, *, /): /
Enter second number: 0

Error: Cannot divide by zero!

Perform another calculation? (y/n): n

Thank you for using Simple Calculator. Goodbye!
```

### Advanced Examples

**Decimal Calculations:**
```
Enter first number: 12.5
Enter operator (+, -, *, /): +
Enter second number: 7.3
Result: 12.5 + 7.3 = 19.8
```

**Negative Numbers:**
```
Enter first number: -5
Enter operator (+, -, *, /): *
Enter second number: -4
Result: -5.0 * -4.0 = 20.0
```

## Code Structure

### Core Functions

| Function | Purpose | Parameters | Returns |
|----------|---------|------------|---------|
| `add(a, b)` | Performs addition | a (float), b (float) | float |
| `subtract(a, b)` | Performs subtraction | a (float), b (float) | float |
| `multiply(a, b)` | Performs multiplication | a (float), b (float) | float |
| `divide(a, b)` | Performs division | a (float), b (float) | float |
| `get_number_input(prompt)` | Validates numeric input | prompt (str) | float |
| `get_operator_input()` | Validates operator input | None | str |
| `calculate(num1, num2, operator)` | Executes calculation | num1 (float), num2 (float), operator (str) | float |
| `display_result(num1, num2, operator, result)` | Formats output | num1 (float), num2 (float), operator (str), result (float) | None |

### Program Flow

1. **Initialization**: Display welcome message and supported operations
2. **Input Loop**: Continuously prompt for calculations
3. **Validation**: Ensure all inputs are valid before processing
4. **Calculation**: Perform the requested arithmetic operation
5. **Output**: Display formatted result
6. **Continuation**: Ask user if they want to perform another calculation

## Error Handling

The calculator implements comprehensive error handling:

### Input Validation Errors
- **Invalid Numbers**: Catches `ValueError` when non-numeric input is provided
- **Invalid Operators**: Ensures only +, -, *, / are accepted

### Runtime Errors
- **Division by Zero**: Raises `ZeroDivisionError` with descriptive message
- **Keyboard Interrupt**: Gracefully handles Ctrl+C to exit the program
- **Unexpected Errors**: Catches any other exceptions with error logging

### Error Recovery
- All errors allow the user to continue with new calculations
- Clear error messages guide users to correct their input

## Development Notes

### Code Quality Features
- **Comprehensive Documentation**: Every function includes docstrings
- **Type Hints**: All parameters and return values are documented
- **Modular Design**: Each operation is separated into distinct functions
- **Consistent Formatting**: Follows Python PEP 8 style guidelines

### Testing Recommendations
To test the calculator thoroughly:

1. **Normal Operations**: Test all four operations with positive numbers
2. **Edge Cases**: Test with zero, negative numbers, and decimals
3. **Error Conditions**: Test invalid inputs and division by zero
4. **User Experience**: Verify prompts are clear and output is formatted correctly

## Contributing

When contributing to this calculator:

1. **Maintain Documentation**: Update docstrings for any new functions
2. **Follow Style Guidelines**: Keep code consistent with existing style
3. **Test Thoroughly**: Ensure new features don't break existing functionality
4. **Update README**: Document any new features or changes

## License

This project is open source and available under the MIT License.

---

**Version**: 1.0  
**Last Updated**: February 2026  
**Author**: Development Team
