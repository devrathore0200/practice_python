#  funtions 
# def function_name(parameters):
#     # function body
#     return result

# function_name(arguments)

# types of funtions
# built in funtions and user define funtions


# Type 1: No arguments, no return value

def greet():
    print("Welcome!")

greet()

# Type 2: Arguments, no return value
def add(a, b):
    print(a + b)

add(10, 20)

# Type 3: No arguments, return value
def get_number():
    n = 100
    return n

x = get_number()
print(x)

# Type 4: Arguments and return value
def multiply(a, b):
    return a * b

result = multiply(5, 4)
print(result)

# 
def add(a, b):
    print(a + b)

x = add(10, 20)
print(x)# print none

# Because print() only displays the result. It doesn't send the result back to the caller.


# A. Positional arguments
def student(name, age):
    print(name, age)

# B. Keyword arguments
def student(name, age):
    print(name, age)

student(age=20, name="Dev")

#c default arguments
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Dev")

# D. Variable-length positional arguments (*args)
def total(*numbers):
    print(numbers)
    print(sum(numbers))

total(10, 20, 30)
total(5, 10, 15, 20, 25)

# E. Variable-length keyword arguments (**kwargs)
def details(**data):
    print(data)

details(name="Dev", age=20, city="Mathura")


# lambda arguments: expression

square = lambda x: x * x

print(square(5))

add = lambda a, b: a + b

print(add(10, 20))

# 10. Recursion
# Definition: Recursion is a technique in which a function calls itself
def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))

# scope of variables
# A. Local variable
# Created inside a function

def demo():
    x = 10
    print(x)

demo()

# global variables
x = 100

def demo():
    print(x)

demo()


# example
def calculate_bill(price, quantity):
    return price * quantity

def calculate_discount(bill):
    if bill >= 3000:
        return bill * 0.15
    elif bill >= 1500:
        return bill * 0.10
    else:
        return 0

def calculate_tax(amount):
    return amount * 0.05

bill = calculate_bill(500, 4)
discount = calculate_discount(bill)

after_discount = bill - discount
tax = calculate_tax(after_discount)

final_amount = after_discount + tax

print("Bill:", bill)
print("Discount:", discount)
print("Tax:", tax)
print("Final amount:", final_amount)


# . How to convert local scope into global scope?
def add():
    global a
    a = 10

add()
print(a)

x = 10

def change():
    global x
    x = 50

change()
print(x)

# 5. What is the nonlocal keyword?
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 50

    inner()
    print(x)

outer()


