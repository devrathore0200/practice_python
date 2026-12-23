# concept of f string


name = "Dev"
age = 20

print("My name is", name, "and my age is", age)

# f"Your text {variable}"

# f"normal text {expression}"

name = "Dev"
age = 20
price = 99.50
is_student = True

print(f"Name: {{name}}")
print(f"Age: {age}")
print(f"Price: {price}")
print(f"Student: {is_student}")


my_list = [10, 20, 30]
my_tuple = (10, 20, 30)
my_set = {10, 20, 30}
my_dict = {"name": "Dev", "age": 20}

print(f"List: {my_list}")
print(f"Tuple: {my_tuple}")
print(f"Set: {my_set}")
print(f"Dictionary: {my_dict}")


age = 20

print(f"Status: {'Eligible' if age >= 18 else 'Not Eligible'}")

price = 125.67891

print(f"Price: {price:.2f}")

# left alingment 
name = "Dev"

print(f"{name:<10}Hello")

# right alingnment
name = "Dev"

print(f"{name:>10}")

# cemter alingment
name = "Dev"

print(f"{name:^10}")

name = "Dev"

print(f"{name:*<10}")
print(f"{name:*>10}")
print(f"{name:*^10}")

#add ing zero
num = 25

print(f"{num:05}")

# if we want to comas
salary = 1500000

print(f"Salary: {salary:,}")

# if  percentage
percentage = 0.8567

print(f"Percentage: {percentage:.2%}")

# for binary octahadel hexadecimal 
num = 25

print(f"Binary: {num:b}")
print(f"Octal: {num:o}")
print(f"Hexadecimal: {num:x}")
print(f"Hexadecimal: {num:X}")

# 
student = {
    "name": "Dev",
    "age": 20,
    "marks": 85
}

print(f"Name: {student['name']}")
print(f"Age: {student['age']}")
print(f"Marks: {student['marks']}")

# we can call funtions insid f string
name = "dev rathore"

print(f"Uppercase: {name.upper()}")
print(f"Lowercase: {name.lower()}")
print(f"Title: {name.title()}")
print(f"Length: {len(name)}")



# advance f-string
name = "Dev"
age = 20
marks = 90

print(f"{name=}")
print(f"{age=}")
print(f"{marks=}")

a = 10
b = 20

print(f"{a + b=}")

# nexted f-string
width = 10
name = "Dev"

print(f"{name:>{width}}")


# advance date and time formating
from datetime import datetime

now = datetime.now()

print(f"Date: {now:%d-%m-%Y}")
print(f"Time: {now:%H:%M:%S}")
print(f"Day: {now:%A}")
print(f"Month: {now:%B}")



# if you want aplly sugn in front of value
a = 100
b = -50

print(f"{a:+}")
print(f"{b:+}")

# diffrnrence foramte %

name = "Dev"
age = 20

# F-string
print(f"My name is {name}, age {age}")

# format()
print("My name is {}, age {}".format(name, age))

# Old style
print("My name is %s, age %d" % (name, age))


# example 
name = input("Enter student name: ")
roll = int(input("Enter roll number: "))

m1 = float(input("Enter subject 1 marks: "))
m2 = float(input("Enter subject 2 marks: "))
m3 = float(input("Enter subject 3 marks: "))

total = m1 + m2 + m3
percentage = total / 3

result = "PASS" if all(m >= 33 for m in [m1, m2, m3]) else "FAIL"

print("\n========== MARKSHEET ==========")
print(f"Name       : {name}")
print(f"Roll No.   : {roll}")
print(f"Subject 1  : {m1:.2f}")
print(f"Subject 2  : {m2:.2f}")
print(f"Subject 3  : {m3:.2f}")
print("-" * 30)
print(f"Total      : {total:.2f}/300")
print(f"Percentage : {percentage:.2f}%")
print(f"Result     : {result}")
print("=" * 30)







