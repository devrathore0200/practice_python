# type casting 
a = "10"
b = "2.5"
c = a + b
print(c)
print(type(c))

print(float("25.5"))  # 25.5
print(float(10))      # 10.0
print(float(True))    # 1.0

print(str(10.5))  # '10.5'
print(str(True))  # 'True'

print(bool(1))       # True
print(bool(0))       # False
print(bool(""))      # False
print(bool("Hello")) # True

l = "dev"
print(list(l))
print(tuple(l))
print(set(l))

x = tuple([10, 20, 30])
print(x)

x = set([10, 20, 20, 30])
print(x)

x = dict([("name", "Dev"), ("age", 18)])
print(x)

print(chr(66))
print(ord("e"))

x = "10.5"
y = int(float(x))
print(y)




















