# brek and continue 
# for variable in iterable:
#     if condition:
#         break

for i in range(1, 11):
    if i == 5:
        break

    print(i)

i = 1

while i <= 10:
    if i == 6:
        break

    print(i)
    i += 1

while True:
    name = input("Enter your name: ")

    if name == "exit":
        break

    print("Hello", name)

# for variable in iterable:
#     if condition:
#         continue

for i in range(1, 6):
    if i == 3:
        continue

    print(i)

i = 0

while i < 5:
    i += 1

    if i == 3:
        continue

    print(i)

for i in range(1, 11):

    if i % 2 != 0:
        continue

    print(i)