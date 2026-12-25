# all about rcurtions this the topic funtions 
# Recursion is a programming technique in which a function calls itself to solve a problem.



def show(n):

    if n == 0:       # Base case
        return

    print(n)

    show(n - 1)      # Recursive case


show(5)

# Important
#  Without a correct base case, recursion may continue until Python raises a RecursionError.




# Types of recursion
# There are several ways recursion can be written.


# A. Direct recursion
# A function directly calls itself.

def fun(n):
    if n == 0:
        return

    print(n)
    fun(n - 1)


fun(5)


# b-indeirect recutions
def even(n):
    if n == 0:
        print("Even")
        return

    odd(n - 1)


def odd(n):
    if n == 0:
        print("Odd")
        return

    even(n - 1)


even(5)


# C. Tail recursion
# A recursive call is the final operation performed by a function.


def show(n):
    if n == 0:
        return

    print(n)
    return show(n - 1)


show(5)



# D. Non-tail recursion
# Some work remains after the recursive call returns.


def show(n):
    if n == 0:
        return

    show(n - 1)
    print(n)


show(5)


# exaple
def print_num(n):

    if n == 0:
        return

    print_num(n - 1)

    print(n)


print_num(5)


#
def print_num(n):

    if n == 0:
        return

    print(n)

    print_num(n - 1)


print_num(5)

# sum of n numbers of integers 
def total(n):

    if n == 0:
        return 0

    return n + total(n - 1)


print(total(5))

# factorial recurtions

def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


print(factorial(5))



# fibonacci series
def fibonacci(n):

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


for i in range(10):
    print(fibonacci(i), end=" ")


# chek pallindrome with the recurtions
def palindrome(s):

    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return palindrome(s[1:-1])


print(palindrome("madam"))


# caculate power

def power(a, n):

    if n == 0:
        return 1

    return a * power(a, n - 1)


print(power(2, 5))



# find gretest common divisor 

def gcd(a, b):

    if b == 0:
        return a

    return gcd(b, a % b)


print(gcd(12, 18))


# recurtions with list 

def display(arr, index):

    if index == len(arr):
        return

    print(arr[index])

    display(arr, index + 1)


numbers = [10, 20, 30, 40, 50]

display(numbers, 0)


# find the sum if the elements 
def list_sum(arr, index):

    if index == len(arr):
        return 0

    return arr[index] + list_sum(arr, index + 1)


numbers = [10, 20, 30, 40]

print(list_sum(numbers, 0))


# find the maximum elements


def find_max(arr, index):

    if index == len(arr) - 1:
        return arr[index]

    maximum = find_max(arr, index + 1)

    return max(arr[index], maximum)


numbers = [10, 50, 20, 80, 30]

print(find_max(numbers, 0))




# 
# def function_name(parameters):

#     # 1. Base case
#     if stopping_condition:
#         return result

#     # 2. Smaller problem
#     result = function_name(smaller_input)

#     # 3. Combine and return
#     return result