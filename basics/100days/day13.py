# strings methods

# case convertions methods
item = "milk in the house baby"
print(item.upper())
print(item.lower())
print(item.isupper())
print(item.islower())
print(item.capitalize())
print(item.title())
print(item.istitle())
print(item.swapcase())# cahnge the letter to uppecase to smaller and vica versa
print(item.isalnum())
print(item.isdigit())
print(item.isdecimal())
print(item.isspace())
print(item.isascii())

# for serching and finding methods
text = "Python Programming Python"

print(text.find("Python"))       # 0
print(text.count("Python"))      # 2
print(text.startswith("Python")) # True
print(text.endswith("Python"))   # True

# removing space cahraters
name = "   Dev   "

print(name.strip())
print(name.lstrip())
print(name.rstrip())
text = "Python Programming"

result = text.removeprefix("Python ")

print(result)

filename = "notes.txt"

result = filename.removesuffix(".txt")

print(result)

# removing spaces and splinting
vaue = "nobody have anything some have nothing spend the things"

print(vaue.replace("nobody","Dev"))
print(vaue.split())
print(vaue.partition("some"))

words = ["I", "love", "Python"]

result = " ".join(words)
print(result)

# 
name = "Dev"

print("Hello {}".format(name))# insert value into a placeholders
print(name.center(10, "-"))# center the string
print("25".zfill(5))# Adds zeros on the left





# diferent methods
# f string
name = "Dev"
age = 18

print(f"My name is {name} and age is {age}")

# using formate
print("My name is {} and age is {}".format("Dev", 18))

# using modulas formating
name = "Dev"
age = 18

print("My name is %s and age is %d" % (name, age))

























