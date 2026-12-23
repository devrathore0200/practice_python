# loops
# for variable in iterable:
#     # Statements

for i in range(10, 0, -1):
    print(i)

for i in range(2, 7):
    print(i)

# string loop
name = "Python"

for char in name:
    print(char)


# list loops 
numbers = [10, 20, 30, 40]

for num in numbers:
    print(num)

# tuples loops
numbers = (10, 20, 30)

for num in numbers:
    print(num)

# set loops
numbers = {10, 20, 30}

for num in numbers:
    print(num)

#dictionary
student = {"name": "Dev", "age": 18}

for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)

# break staments 
for i in range(1, 10):
    if i == 5:
        break
    print(i)

# continue staments
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# pass
for i in range(5):
    if i == 2:
        pass
    print(i)


# for ke sathbhi else use hota hai
for i in range(5):
    print(i)
else:
    print("Loop completed")

# nested loop

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

# use of enumerate
names = ["Dev", "Rahul", "Aman"]

for index, name in enumerate(names):
    print(index, name)

for index, name in enumerate(names, start=1):
    print(index, name)


# uing zip
names = ["Dev", "Rahul", "Aman"]
marks = [85, 90, 75]

for name, mark in zip(names, marks):
    print(name, mark)

# for revesed numbers
numbers = [10, 20, 30, 40]

for num in reversed(numbers):
    print(num)


# len funtions
names = ["Dev", "Rahul", "Aman"]

for i in range(len(names)):
    print(names[i])

# list 
numbers = []

for i in range(1, 6):
    numbers.append(i)

print(numbers)
# list compahetions
# new_list = [expression for item in iterable if condition]
numbers = [i for i in range(1, 6)]

print(numbers)

even = [i for i in range(1, 11) if i % 2 == 0]

print(even)
# new_list = [value_if_true if condition else value_if_false for item in iterable]
numbers = [1, 2, 3, 4, 5, 6]

result = ["Even" if x % 2 == 0 else "Odd" for x in numbers]

print(result)

numbers = range(1, 21)

result = [x for x in numbers if x % 2 == 0 if x % 3 == 0]

print(result)

# for nexted list
result = [(x, y) for x in range(1, 3) for y in range(1, 3)]

print(result)