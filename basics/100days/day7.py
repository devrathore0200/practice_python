# operators 
# airthmetic operation
a = 25
b = 27
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b)
print(a%b)
# assignment operators
a += 20
a -= 20
a /= 20
a *= 20
a //= 20
a **= 20
a %= 20
#compartion operators 
a != b   
a == b   
a >= b   
a <= b   
a > b   
a < b   

# logical operators 

print(a and b)
print(a or b)
print(not a)

# bitwise oprators
# bitwise and 5 & 3 = 1
# \|	Bitwise OR	5 \| 3 = 7
# ^	Bitwise XOR	5 ^ 3 = 6
# ~	Bitwise NOT	~5 = -6
# <<	Left Shift	5 << 1 = 10
# >>	Right Shift	5 >> 1 = 2

# membership operators 
a = [21,23,54,6,54,23,0]
print(50 in a)
print(23 in a)
print(23  not in a)
print(67  not in a)

# identity operators
a = [10, 20]
b = a
c = [10, 20]

print(a is b)  # True
print(a is c)  # False
print(a == c)  # True
