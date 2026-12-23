# list is cover 
# create a list 
marks = [80, 75, 90, 65, 85]
print(marks)

# create a empty list 
a = []
b = list()

print(a)
print(b)

a = list("PYTHON")
print(a)

a = list(range(1, 6))
print(a)

# indexing
a = [10, 20, 30, 40, 50]

print(a[0])  # 10
print(a[1])  # 20
print(a[2])  # 30
print(a[3])  # 40

# negative indexing

a = [10, 20, 30, 40, 50]

print(a[-1])  # 50
print(a[-2])  # 40
print(a[-3])  # 30

# slicing

a = [10, 20, 30, 40, 50, 60]

print(a[1:4])

# 

a = [10, 20, 30, 40, 50]

print(a[:3])    # [10, 20, 30]
print(a[2:])    # [30, 40, 50]
print(a[::2])   # [10, 30, 50]
print(a[::-1])  # [50, 40, 30, 20, 10]

# list are mutable 

a = [10, 20, 30, 40]

a[1] = 100

print(a)



# properties
# 2. Important characteristics of lists
# Python lists have five important properties:
# Property	Meaning
# Ordered	Elements maintain their order
# Mutable	You can change elements
# Indexed	You can access elements by index
# Duplicates allowed	Same value can appear multiple times
# Heterogeneous	Different data types can be stored

# operators
# A. Concatenation (+)
a = [10, 20]
b = [30, 40]

print(a + b)

# b replication
a = [10, 20]

print(a * 3)

# membership operators
a = [10, 20, 30]

print(20 in a)      # True
print(50 not in a)  # True


# loping thorugh a list 
a = [10, 20, 30, 40]

for i in a:
    print(i)

# while loop 
a = [10, 20, 30, 40]

i = 0

while i < len(a):
    print(a[i])
    i += 1

# using range 
a = [10, 20, 30, 40]

for i in range(len(a)):
    print(a[i])

# using enumerate
a = ["Python", "Java", "C++"]

for index, value in enumerate(a):
    print(index, value)


# taking input from a user
n = int(input("Enter number of elements: "))

a = []

for i in range(n):
    x = int(input("Enter number: "))
    a.append(x)

print(a)

# List comprehension

a = [i for i in range(1, 6)]

print(a)

a = [1, 2, 3, 4, 5, 6, 7, 8]

even = [i for i in a if i % 2 == 0]

print(even)

a = [1, 2, 3, 4, 5]

result = ["Even" if i % 2 == 0 else "Odd" for i in a]

print(result)

# nexted list 
a = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

print(a)

print(a[0][0])  # 10
print(a[1][1])  # 50
print(a[2][2])  # 90

# loop for 2d list
for row in a:
    for value in row:
        print(value, end=" ")
    print()

# 14. Copying lists: Important concept
a = [10, 20, 30]
b = a

b.append(40)

print(a)
print(b)

# shllow copy
a = [10, 20, 30]
b = a.copy()

b.append(40)

print(a)
print(b)


# unpacking list 
a = [10, 20, 30]

x, y, z = a

print(x)
print(y)
print(z)

# for reamining value
a = [10, 20, 30, 40, 50]

first, *middle, last = a

print(first)
print(middle)
print(last)
