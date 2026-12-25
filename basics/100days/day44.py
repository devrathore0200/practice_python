# this the work of to import methods 

import math

print(math.sqrt(25))


# 2. Different methods of importing
# Python provides several ways to import modules.

# The most important ones are:
# Method	Syntax
# Import complete module	import math
# Import specific function	from math import sqrt
# Import multiple functions	from math import sqrt, ceil
# Import with alias for refrence 	import math as m
# Import function with alias	from math import sqrt as s
# Import everything	from math import *
# Import submodule	import package.module


import math

print(math.sqrt(25))
print(math.ceil(10.2))
print(math.floor(10.8))



import math as m

print(m.sqrt(25))
print(m.factorial(5))


from math import sqrt as s

print(s(49))




# 
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

import math as m
import random as r
import statistics as st

print(m.sqrt(64))
print(r.randint(1, 10))
print(st.mean([10, 20, 30]))


#This displays names available in the current scope.
import math

print(dir())


# the help funtions The help() function provides documentation about modules, functions, and classes.
def add(a, b):
    return a + b

if __name__ == "__main__":
    print(add(10, 20))
    print("Calculator running directly")

# import calculator

# print(calculator.add(50, 50))


import importlib

module = importlib.import_module("math")

print(module.sqrt(81))




# 11. Important built-in Python modules
# Python includes many useful modules. You don't need to install these separately.
# Module	Purpose
# math	Mathematical operations
# random	Generate random values
# statistics	Statistical calculations
# datetime	Date and time
# time	Time-related operations
# os	Operating system operations
# sys	Python interpreter information
# json	JSON data handling
# csv	CSV file handling
# re	Regular expressions
# collections	Specialized data structures
# itertools	Efficient iteration tools
# functools	Higher-order functions and utilities
# pathlib	File and directory paths
# string	String constants and utilities


import datetime

from datetime import datetime, date, time


# /A. Current date and time – datetime.now()
import datetime

now = datetime.datetime.now()

print(now)




# B. Only current date – date.today()
from datetime import date

today = date.today()

print(today)


# C. Only current time
from datetime import datetime

current_time = datetime.now().time()

print(current_time)



# 
from datetime import datetime

now = datetime.now()

print(now.year)
print(now.month)
print(now.day)

print(now.hour)
print(now.minute)
print(now.second)



# apni date aor time banana
from datetime import datetime

my_date = datetime(2026, 12, 25, 10, 30, 45)

print(my_date)


# date fomating ka istmal krake
from datetime import datetime

now = datetime.now()

print(now.strftime("%d-%m-%Y"))
print(now.strftime("%d/%m/%Y"))
print(now.strftime("%H:%M:%S"))
print(now.strftime("%A"))
print(now.strftime("%B"))



# time.sleep(3) program ko 3 seconds ke liye pause karega.
import time

print("Hello")

time.sleep(3)

print("Welcome")

# curent time
import time

current = time.localtime()

print(current.tm_year)
print(current.tm_mon)
print(current.tm_mday)
print(current.tm_hour)
print(current.tm_min)
print(current.tm_sec)