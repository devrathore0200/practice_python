# set is method 


#set_name.add(element) 


# 
numbers = {10, 20, 30}

numbers.add(40)

print(numbers)

# set_name.update(iterable)
numbers = {10, 20}

numbers.update([30, 40, 50])

print(numbers)


# set
a = {1, 2}

a.add((3, 4))
print(a)


# C. remove()
#remove a elment from the set 

numbers = {10, 20, 30}

numbers.remove(20)

print(numbers)

# Important: If the element does not exist, remove() raises a KeyError.


# discard
numbers = {10, 20, 30}

numbers.discard(50)

print(numbers)
# No error occurs if the element is missing.


# pop
# Removes and returns an arbitrary element.
numbers = {10, 20, 30}

value = numbers.pop()

print(value)
print(numbers)
# The removed element is not guaranteed to be the first or last element.


# clear() remove all the elemnts
numbers = {10, 20, 30}

numbers.clear()

print(numbers)


# copy() create the shdow copy
a = {10, 20, 30}

b = a.copy()

print(a)
print(b)


# methmetical operators impotants for dsa
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# A. Union (|)
# Union combines all unique elements from both sets.

print(A | B)

print(A.union(B))


# B. Intersection (&)
# Intersection returns common elements.
# print(A & B)
print(A.intersection(B))


# differemnce
print(A - B)


# D. Symmetric Difference (^)
# Returns elements that are present in either set but not in both.
print(A ^ B)

print(A.symmetric_difference(B))


# supset and subset 
A = {1, 2, 3, 4, 5}
B = {2, 3}


# A. Subset (<=)
# A set is a subset of another set if every element of the first set exists in the second set.
print(B <= A)


print(B.issubset(A))


# B. Proper subset (<)
# A is a proper subset of B if all elements of A exist in B, but A and B are not equal.
A = {1, 2}
B = {1, 2, 3}

print(A < B)


# C. Superset (>=)
# A set is a superset if it contains all elements of another set.

print(A >= B)
print(A.issuperset(B))

# D. Proper superset (>)

A = {1, 2, 3}
B = {1, 2}

print(A > B)

# disjoint

A = {1, 2, 3}
B = {4, 5, 6}

print(A.isdisjoint(B))



# set comprihentions 
# {expression for item in iterable if condition}

squares = {x ** 2 for x in range(1, 6)}

print(squares)


even = {x for x in range(1, 21) if x % 2 == 0}

print(even)


# remove duplicate 
numbers = [10, 20, 10, 30, 20, 40]

unique = {x for x in numbers}

print(unique)



# 9. Frozenset – Immutable Set
# A frozenset is an immutable version of a set


numbers = frozenset([10, 20, 30, 40])

print(numbers)
print(type(numbers))


#Difference between set and frozenset
# Feature	Set	Frozenset
# Mutable	Yes	No
# Add elements	Yes	No
# Remove elements	Yes	No
# Union	Yes	Yes
# Intersection	Yes	Yes
# Difference	Yes	Yes
# Hashable	No	Yes
# Dictionary key	No	Yes 



# 
numbers = frozenset([10, 20, 30])

# numbers.add(40) give error

# important
# A set can store only hashable objects.

# Hashable objects have a hash value that remains stable during their lifetime.
a = {
    10,
    20.5,
    "Python",
    (1, 2, 3),
    True
}

print(a)

# not allowed

# a = {[1, 2], [3, 4]} give error unhahble type
a = {(1, 2), (3, 4)}       # Valid

b = {(1, [2, 3])}          # Invalid


# nexted set 
a = {{1, 2}, {3, 4}}

a = {
    frozenset([1, 2]),
    frozenset([3, 4])
}

print(a)


