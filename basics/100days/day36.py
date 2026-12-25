# today we learn try except handle 

# Exception	Meaning	Example
# ValueError	Invalid value	"int(""abc"")"
# TypeError	Wrong data type	"""10"" + 5"
# ZeroDivisionError	Division by zero	10 / 0
# NameError	Variable not defined	print(x)
# IndexError	Invalid list index	[10,20][5]
# KeyError	Dictionary key missing	"d[""age""]"
# FileNotFoundError	File doesn't exist	Opening missing file
# AttributeError	Attribute doesn't exist	10.append(5)
# ImportError	Import problem	Failed import
# OverflowError	Numeric overflow	Excessive numeric operation in certain functions




try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print(result)

except ValueError:
    print("Please enter a valid integer")

except ZeroDivisionError:
    print("Number cannot be zero")


# multiple exception handling
try:
    num = int(input("Enter number: "))
    print(100 / num)

except (ValueError, ZeroDivisionError):
    print("Invalid input or division by zero")



# try:
#     # risky code

# except:
#     # handles error

# else:
#     # executes if no exception occurs


# 
try:
    num = int(input("Enter number: "))
    result = 100 / num

except ValueError:
    print("Enter an integer")

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Result:", result)


# 
# try:
#     # risky code

# except:
#     # handle error

# finally:
#     # cleanup code


try:
    num = int(input("Enter number: "))
    print(100 / num)

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Program execution completed")



# with all the things 
# try:
#     # risky code

# except ValueError:
#     # handle ValueError

# except ZeroDivisionError:
#     # handle ZeroDivisionError

# else:
#     # executes when try succeeds

# finally:
#     # executes during normal completion,
#     # whether an exception occurred or not



# understndin the keywords of exceptions
try:
    num = int("hello")

except ValueError as e:
    print("Error:", e)



# nexted try except 

try:
    num = int(input("Enter number: "))

    try:
        result = 100 / num
        print(result)

    except ZeroDivisionError:
        print("Cannot divide by zero")

except ValueError:
    print("Please enter an integer")



# raise error in python Python allows you to generate your own exceptions using raise.
# raise ExceptionType("Error message")


age = int(input("Enter your age: "))

if age < 0:
    raise ValueError("Age cannot be negative")

print("Your age is:", age)


try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise ValueError("You must be 18 or older")

except ValueError as e:
    print(e)




# example of real world 

class InsufficientBalanceError(Exception):
    pass


balance = 1000
withdraw = 1500

try:
    if withdraw > balance:
        raise InsufficientBalanceError("Insufficient balance")

except InsufficientBalanceError as e:
    print(e)





