# COS202 Assignment
# Mathematical Calculator (MC)

print("MATHEMATICAL CALCULATOR")
print("1 = Addition")
print("2 = Subtraction")
print("3 = Multiplication")
print("4 = Division")
print("5 = Integer Division")
print("6 = Power")
print("7 = Modulus")
print("C = Clear")
print("OFF = Exit")

result = 0

while True:
    op = input("\nEnter operation: ")

    if op == "OFF":
        break

    elif op == "C":
        result = 0
        print("Result cleared")

    elif op == "1":
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = a + b
        print("Result =", result)

    elif op == "2":
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = a - b
        print("Result =", result)

    elif op == "3":
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = a * b
        print("Result =", result)

    elif op == "4":
        a = float(input("First number: "))
        b = float(input("Second number: "))
        if b == 0:
            print("Cannot divide by zero")
        else:
            result = a / b
            print("Result =", result)

    elif op == "5":
        a = float(input("First number: "))
        b = float(input("Second number: "))
        if b == 0:
            print("Cannot divide by zero")
        else:
            result = a // b
            print("Result =", result)

    elif op == "6":
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = a ** b
        print("Result =", result)

    elif op == "7":
        a = float(input("First number: "))
        b = float(input("Second number: "))
        if b == 0:
            print("Cannot divide by zero")
        else:
            result = a % b
            print("Result =", result)

    else:
        print("Invalid operation")
