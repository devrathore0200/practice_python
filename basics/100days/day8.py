# calculators
a = int(input("enter the value 1:")) 
b = int(input("enter the value 2:")) 
c = input("enter ther sign: ")
if c in ["+","*","-","/"]:
    print("calculate is happning...")
    if c == "+":
        print(f"{a + b}")
    elif c == "-":
        print(f"{a - b}")
    elif c == "/":
        print(f"{a / b}")
    elif c == "*":
        print(f"{a * b}")
    else:
        print("calculator does not have this symbol")
else:
    print("calculating is not hapning ")

































