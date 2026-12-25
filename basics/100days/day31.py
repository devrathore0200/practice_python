# to aaj ham padhe ge set 
# A set is an unordered collection of unique elements.

num = {12,34,26,57,342,123,6,4,3,34,23,43,5,12}
print(num)


# Important properties:
# Property	Set
# Ordered	No
# Allows duplicates	No
# Mutable	Yes
# Indexing	Not supported
# Slicing	Not supported
# Allows mixed data types	Yes
# Allows mutable elements	No
# Allows immutable elements	Yes


# create a set
numbers = {10, 20, 30, 40}

print(numbers)
print(type(numbers))


#other merthod 
numbers = set([10, 20, 30, 40])

print(numbers)


a = set([1, 2, 3])
b = set((10, 20, 30))
c = set("hello")

print(a)
print(b)
print(c)



# create empty set 
a = set()

print(a)
print(type(a))



# how t asses aset 
numbers = {10, 20, 30}

# print(numbers[0]) give type error

# corect method use a loop
numbers = {10, 20, 30, 40}

for num in numbers:
    print(num)

numbers = {10, 20, 30}

print(20 in numbers)
print(50 not in numbers)


# set coprehentions 

# {expression for item in iterable if condition}


squares = {x ** 2 for x in range(1, 6)}

print(squares)


even = {x for x in range(1, 21) if x % 2 == 0}

print(even)


numbers = [10, 20, 10, 30, 20, 40]

unique = {x for x in numbers}

print(unique)