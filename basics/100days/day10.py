# taking inputs of the value
name = input("enter the name: ")
age = int(input("ente the age: "))

# its suporrts string methods 
name = input("Enter name: ").upper()
print(name)

# multiple inputs
a, b = input("Enter two numbers: ").split()

print(a)
print(b)

a, b = map(int, input("Enter two numbers: ").split())

print(a + b)

numbers = list(map(int, input().split()))
print(numbers)

















