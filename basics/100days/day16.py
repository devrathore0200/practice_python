# match stments 

# match variable:
#     case value1:
#         # Code
#     case value2:
#         # Code
#     case _:
#         # Default code

day = int(input("enter the value: "))

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("thursday")
    case 5:
        print("friday")
    case 6:
        print("sturday")
    case 7:
        print("sunday")
    case _ if day ==0:
        print("sunday ho ya monday roz khu unday")
    case _ if day <=10:
        print("sunday ho ")
    case _:
        print("print enter the value b/w 1 to 7")

day = int(input("Enter the value: "))

choice = 5

match choice:
    case 1:
        print("Start")
    case 2:
        print("Stop")
    case _:
        print("Invalid choice")



