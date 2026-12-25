# doc string 
# A Docstring (Documentation String) is a string used to describe what a Python module, class, or function does.


def function_name():
    """Explain what this function does."""
    pass


def greet():
    """Display a welcome message."""
    print("Welcome to Python!")


greet()




def add(a, b):
    """
    Add two numbers.

    Args:
        a (int): First number.
        b (int): Second number.

    Returns:
        int: Sum of both numbers.
    """
    return a + b


print(add(10, 20))
print(add.__doc__)


# 3. Types of Docstrings
# There are three commonly used places for docstrings:
# 1. Module docstring – describes the Python file.
# 2. Class docstring – describes a class.
# 3. Function or method docstring – describes a function or method.






# method one
def add(a, b):
    """Return the sum of two numbers."""
    return a + b


print(add.__doc__)

# method two 
def add(a, b):
    """Return the sum of two numbers."""
    return a + b


help(add)








"""
Simple Calculator

This module performs basic mathematical operations.
"""


def add(a, b):
    """Return the addition of two numbers."""
    return a + b


def subtract(a, b):
    """Return the subtraction of two numbers."""
    return a - b


def multiply(a, b):
    """Return the multiplication of two numbers."""
    return a * b


def divide(a, b):
    """
    Divide two numbers.

    Args:
        a (float): First number.
        b (float): Second number.

    Returns:
        float: Division result.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    return a / b


print(add(10, 20))
print(subtract(20, 10))
print(multiply(10, 5))
print(divide(20, 4))



# pep 9 
# EP 8 (Python Enhancement Proposal 8) is the official Python style guide. It provides rules and recommendations 
# for writing clean, readable, and consistent Python code.
