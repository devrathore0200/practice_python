# list methods
# A. Adding elements

# Method	Purpose	Example
# append()	Adds one element at the end	a.append(50)
# extend()	Adds multiple elements	a.extend([50,60])
# insert()	Adds element at a particular index	a.insert(1,100)

a = [10, 20, 30]
a.append(40)

print(a)

a = [10, 20]
a.extend([30, 40])

print(a)

a = [10, 20, 30]
a.insert(1, 100)

print(a)

# B. Removing elements

# Method	Purpose
# remove()	Removes the first matching value
# pop()	Removes and returns an element
# clear()	Removes all elements

a = [10, 20, 30, 20]
a.remove(20)

print(a)

a = [10, 20, 30]

x = a.pop()

print(x)
print(a)

a = [10, 20, 30]
a.clear()

print(a)


# # C. Searching and counting
# Method	Purpose
# index()	Returns the index of the first matching value
# count()	Counts occurrences of a value

a = [10, 20, 30, 20, 40]

print(a.index(20))
print(a.count(20))

# D. Sorting and reversing

a = [50, 10, 40, 20, 30]

a.sort()

print(a)
a.sort(reverse=True)

a = [10, 20, 30, 40]

a.reverse()

print(a)


# 8. Important built-in functions used with lists
# These are not list methods, but Python functions that work with lists.
# Function	Purpose	Example
# len()	Number of elements	len(a)
# sum()	Sum of numbers	sum(a)
# max()	Largest element	max(a)
# min()	Smallest element	min(a)
# sorted()	Returns a sorted list	sorted(a)
# any()	Checks if any element is true	any(a)
# all()	Checks if all elements are true	all(a)
# enumerate()	Gives index and value	enumerate(a)
# reversed()	Returns reverse iterator	reversed(a)

