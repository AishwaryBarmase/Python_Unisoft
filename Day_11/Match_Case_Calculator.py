a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = input("Enter the operator (+, -, *, /): ")

match c:
    case "+":
        print("Addition", a+b)
    case "-":
        print("Subtraction", a-b)
    case "*":
        print("Multiplication", a*b)
    case "/":
        print("Division", a/b)
    case _:
        print("Invalid Operator")