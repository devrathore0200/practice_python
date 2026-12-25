# for with else 

for i in range(1,6):
    print(i)
else:
    print("sorry no i is here")


# 
for i in range(1, 6):
    if i == 3:
        break
    print(i)
else:
    print("Loop completed")


for i in range(1, 6):
    if i == 3:
        continue
    print(i)
else:
    print("Loop completed")


numbers = [10, 20, 30, 40, 50]

target = int(input("Enter number to search: "))

for num in numbers:
    if num == target:
        print("Number found")
        break
else:
    print("Number not found")



# example
num = int(input("Enter a number: "))

if num <= 1:
    print("Not Prime")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")




for i in range(1, 4):
    for j in range(1, 4):
        if j == 2:
            break
    else:
        print("Inner loop completed")

    print("Outer loop:", i)



# while with else satement
i = 1

while i <= 5:
    print(i)
    i += 1
else:
    print("Loop completed")



i = 1

while i <= 5:
    if i == 3:
        break

    print(i)
    i += 1
else:
    print("Loop completed")




i = 0

while i < 5:
    i += 1

    if i == 3:
        continue

    print(i)

else:
    print("Loop completed")



i = 10

while i < 5:
    print(i)
else:
    print("Condition is False")



correct_password = "python123"
attempt = 3

while attempt > 0:
    password = input("Enter password: ")

    if password == correct_password:
        print("Login successful")
        break

    attempt -= 1
    print("Wrong password")

else:
    print("Account locked")


num = int(input("Enter a number: "))

if num <= 1:
    print("Not Prime")

else:
    i = 2

    while i < num:
        if num % i == 0:
            print("Not Prime")
            break

        i += 1

    else:
        print("Prime")


























