# today we cover enumerate
# 1. What is enumerate()?
# enumerate() is a built-in Python function that allows you to access two things simultaneously while looping:

# 1. Index (position)
# 2. Value (element)


# without enrumate 
fruits = ["apple", "banana", "mango"]

for i in range(len(fruits)):
    print(i, fruits[i])

# with enrumamte
fruits = ["apple", "banana", "mango"]

for index, value in enumerate(fruits):
    print(index, value)



# syntax enumerate(iterable, start=0)

# understnding index and value

names = ["Ram", "Shyam", "Mohan"]

for index, name in enumerate(names):
    print(f"Index: {index}, Name: {name}")


# 
students = ["Amit", "Rahul", "Rohit"]

for index, name in enumerate(students, start=1):
    print(index, name)


# with string
name = "Python"

for index, char in enumerate(name):
    print(index, char)


# exaple 
text = "programming"

for i, ch in enumerate(text):
    if ch in "aeiou":
        print(i, ch)

# with tuple

data = (100, 200, 300, 400)

for i, value in enumerate(data):
    print(i, value)


# with dictionary 
student = {
    "name": "Rahul",
    "age": 20,
    "city": "Mathura"
}

for i, (key, value) in enumerate(student.items()):
    print(i, key, value)

# syntax
# for i, (key, value) in enumerate(student.items()):


# with conditions 
numbers = [10, 15, 20, 25, 30, 35]

for index, num in enumerate(numbers):
    if num % 2 == 0:
        print(index, num)



# convert into a list

numbers = [10, 20, 30]

result = list(enumerate(numbers))

print(result)


numbers = [10, 20, 30]

result = list(enumerate(numbers, start=1))

print(result)



# with list coprihentions

numbers = [10, 20, 30, 40]

result = [(i, num) for i, num in enumerate(numbers)]

print(result)


# 

numbers = [10, 15, 20, 25, 30]

result = [(i, n) for i, n in enumerate(numbers) if n % 2 == 0]

print(result)



# find duplicates 
numbers = [10, 20, 30, 20, 40, 10]

seen = {}

for index, num in enumerate(numbers):
    if num in seen:
        print("Duplicate:", num)
        print("First index:", seen[num])
        print("Current index:", index)
    else:
        seen[num] = index


# 13. Important rules and mistakes
# Rule	Explanation
# Default start	0
# Custom start	enumerate(data, start=1)
# Return type	Enumerate object
# Works with	Iterable objects
# Index changes	Automatically
# Modifies original list	No
# Can use with break	Yes
# Can use with continue	Yes