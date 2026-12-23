# while condition:

    # Statements
    # Update condition

i = 1

while i <= 10:
    print(i)
    i += 1

i = 2

while i <= 20:
    print(i)
    i += 2


q = int(input("enters the value"))
while q<=100 :
    q = int(input("enter the value: "))
print("loop is done baby: ")

# while loop ke sath else bhi use ho skta hai

i = 1

while i <= 3:
    print(i)
    i += 1
else:
    print("Loop completed")

# while True:
    # print("Hello Python") infinete loop

while True:
    choice = input("Enter exit to stop: ")

    if choice == "exit":
        break

    print("Loop is running")

# while loop with python 
names = ["Dev", "Rahul", "Aman"]

i = 0

while i < len(names):
    print(names[i])
    i += 1

# 
secret = 7

while True:
    num = int(input("Guess the number: "))

    if num == secret:
        print("Correct!")
        break
    else:
        print("Try again")