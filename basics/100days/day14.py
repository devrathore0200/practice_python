# if condition:
    # Executes if condition is True
# else:
    # Executes if condition is False

age = 18

if age >= 18:
    print("You are eligible")
else:
    print("You are not eligible")

# nested if else statement 
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")
else:
    print("acha laude")

# short hand properties 
# value_if_true if condition else value_if_false
age = 20

result = "Adult" if age >= 18 else "Minor"

print(result)

num = 7

result = "Even" if num % 2 == 0 else "Odd"

print(result)

num = -5

result = "Positive" if num > 0 else "Negative"

print(result)

# use of bool

name = ""

if name:
    print("Name exists")
else:
    print("Name is empty")

    marks = 85


# if elif operatins
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")



    