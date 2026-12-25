# today we will solve the dictonary provlems 
dic = {
    "dev":100,
    "toyash":101,
    "kunal":102
}

# creaating  empty dictionary
student = {}


# convert dictionary

value = dict(name="dev",age=18)
print(value)


# 2. Important properties of dictionaries
# Property	Explanation
# Ordered	Preserves insertion order
# Mutable	You can change its contents
# Unique keys	Duplicate keys are not allowed
# Values	Can be duplicated
# Keys	Must be hashable
# Indexing	Access using keys, not positions
# Nesting	Dictionaries can contain other dictionaries

# hashble 
data = {
    "name": "Dev",
    10: "Ten",
    3.5: "Decimal",
    (1, 2): "Tuple"
}

# give  error list are imuutanle and unhashble 
# data = {
#     [1, 2]: "List" , # TypeError
# }


# 
data = {
    "name": "Dev",
    "marks": [80, 90, 85],
    "details": {"city": "Mathura"},
    "active": True
}


# assesing dictionary value 

student = {
    "dev":"mathura",
    "toyash":"uttarpradesh",
    "kunal":"mirzapur"
}

print(student["dev"])
print(student["toyash"])
# If the key doesn't exist, square brackets raise KeyError.

print(student.get("name"))
print(student.get("marks"))
# give none if value is note exists


# adding and udating

student = {"name": "Dev"}

student["age"] = 20

print(student)

 
#
student.update({
    "city": "Mathura",
    "course": "Python"
})

print(student)
# update() adds new keys and overwrites existing keys


# deleating dictinary element 

# pop() – removes a specified key and returns its value

student = {"name": "Dev", "age": 20}

result = student.pop("age")

print(result)
print(student)

# pop items
student = {"name": "Dev", "age": 20}

print(student.popitem())
# removes the last inserted pair


# del – deletes a particular key

del student["name"]


# clear the whole dictionary
student.clear()

print(student)


#keys() and value() and dictioanry() 
student = {
    "name": "Dev",
    "age": 20,
    "marks": 85
}

print(student.keys())
print(student.values())
print(student.items())


print(list(student.keys()))
print(list(student.values()))
print(list(student.items()))


# looping theough dictionary

student = {"name": "Dev", "age": 20}

# loop through keys
for key in student:
    print(key)

# loop through value
for value in student.values():
    print(value)

# loop thrugh keys and values

for key, value in student.items():
    print(key, ":", value)


for key in student:
    print(key, student[key])


# cheking keus exist or not
student = {
    "name": "Dev",
    "age": 20
}

print("name" in student)
print("marks" in student)

print("Dev" in student)           # False
print("Dev" in student.values())  # True


# find dictionarty lenght ()
student = {
    "name": "Dev",
    "age": 20,
    "marks": 85
}

print(len(student))


# 12. The setdefault() method
# This method returns the value of a key. If the key does not exist, it inserts the key with the supplied default value.
student = {"name": "Dev"}

result = student.setdefault("age", 20)

print(result)
print(student)

# If the key already exists, it does not overwrite the existing value:

# - get() does not insert a missing key.
# - setdefault() inserts a missing key.



# 13. The fromkeys() method
# Creates a new dictionary using the given keys and a common value.

# dict.fromkeys(iterable, value)

keys = ["name", "age", "city"]

data = dict.fromkeys(keys, None)

print(data)


# dictioanry comprihentions 

# {key_expression: value_expression for item in iterable}

squares = {n: n**2 for n in range(1, 6)}

print(squares)

even = {n: n**2 for n in range(1, 11) if n % 2 == 0}

print(even)


#
names = ["dev", "rahul", "aman"]

result = {name: name.upper() for name in names}

print(result)


# nested dictionary 
students = {
    "student1": {
        "name": "Dev",
        "age": 20
    },
    "student2": {
        "name": "Rahul",
        "age": 21
    }
}

print(students["student1"]["name"])
print(students["student2"]["age"])


# copy of dictionary
a = {
    "name": "Dev",
    "marks": [80, 90]
}

b = a.copy()

b["name"] = "Rahul"
b["marks"].append(95)

print(a)
print(b)


#deep copy
import copy

a = {
    "name": "Dev",
    "marks": [80, 90]
}

b = copy.deepcopy(a)

b["marks"].append(95)

print(a)
print(b)


#  update
a = {"name": "Dev", "age": 20}
b = {"city": "Mathura", "age": 21}

a.update(b)

print(a)


# 
a = {"name": "Dev"}
b = {"age": 20}

a |= b

print(a)

# sort by keys
marks = {
    "Rahul": 80,
    "Aman": 95,
    "Dev": 85
}

result = dict(sorted(marks.items()))

print(result)


# sort by value
result = dict(sorted(marks.items(), key=lambda item: item[1]))

print(result)

# sort by values desanding order
result = dict(sorted(
    marks.items(),
    key=lambda item: item[1],
    reverse=True
))

print(result)



# example 
marks = {
    "Python": 85,
    "HTML": 90,
    "CSS": 80
}

total = sum(marks.values())
average = total / len(marks)

print("Total:", total)
print("Average:", average)
print("Highest:", max(marks, key=marks.get))


# 
text = "programming"

frequency = {}

for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

print(frequency)


# duplicate numbers
numbers = [10, 20, 10, 30, 20, 40]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

for key, value in frequency.items():
    if value > 1:
        print(key, "appears", value, "times")



















