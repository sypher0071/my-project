while True:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    num = int(input("Enter choice (1/2/3/4): "))
    if num == 1:
        print("ADDITION:", num1 + num2)
    elif num == 2:
        print("SUBTRACTION:", num1 - num2)
    elif num == 3:
        print("MULTIPLICATION :",num1*num2)
    elif num ==4:
        print("DIVISION:",num1/num2)
    else:
        print("Invalid input")
