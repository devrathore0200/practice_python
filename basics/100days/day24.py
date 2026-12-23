# tuple 

student = ("Dev", 21, "B.Tech", 85.5)

print(student)

# 2. Properties of Tuple
# Property	Tuple
# Ordered	Yes
# Mutable	No
# Allows duplicate values	Yes
# Allows different data types	Yes
# Supports indexing	Yes
# Supports slicing	Yes
# Supports loops	Yes

# how to create tuple
a = (10, 20, 30, 40)
print(a)

a = 10, 20, 30
print(a)

# 
a = ()
print(type(a))

a = (10)
print(type(a))

a = (10,)
print(type(a))

a = tuple([10, 20, 30])
print(a)


tuple("DEV")       # ('D', 'E', 'V')
tuple([1, 2, 3])   # (1, 2, 3)
tuple({1, 2, 3})   # Tuple containing set elements

# indexing
a = (10, 20, 30, 40, 50)

print(a[0])   # 10
print(a[2])   # 30
print(a[-1])  # 50
print(a[-2])  # 40

# slicing
a = (10, 20, 30, 40, 50, 60)

print(a[1:4])


# give type error
a = (10, 20, 30)

a[0] = 100

# there is trick
a = (10, 20, 30)

b = list(a)
b.append(40)

a = tuple(b)

print(a)



#  built in funtions
a = (10, 20, 30, 40, 50)

print(len(a))       # 5
print(max(a))       # 50
print(min(a))       # 10
print(sum(a))       # 150
print(sorted(a))    # [10, 20, 30, 40, 50]
print(any(a))       # True
print(all(a))       # True

a = (10, 20, 10, 30, 10)

print(a.count(10))

a = (10, 20, 30, 20)

print(a.index(20))


# concetinations
a = (10, 20)
b = (30, 40)

print(a + b)

# repitaions
a = (10, 20)

print(a * 3)

# membesr ship
a = (10, 20, 30)

print(20 in a)      # True
print(50 not in a)  # True

# compartion
print((10, 20) == (10, 20))  # True
print((10, 20) < (10, 30))   # True

# loop
a = (10, 20, 30, 40)

for i in a:
    print(i)

# while loop
a = (10, 20, 30, 40)

i = 0

while i < len(a):
    print(a[i])
    i += 1

# unpacing tuple
student = ("Dev", 21, "B.Tech")

name, age, course = student

print(name)
print(age)
print(course)

# nexted tuple
student = (
    ("Dev", 21),
    ("Rahul", 22),
    ("Aman", 20)
)

print(student[0])
print(student[0][0])

# 
a = (10, 20, [30, 40])

a[2].append(50)

print(a)

# 
a = [(10, 20), (30, 40)]

a[0] = (100, 200)

print(a)

# real world example

def calculate(a, b):
    return a + b, a - b

result = calculate(10, 5)

print(result)