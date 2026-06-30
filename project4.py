print("simple calculator")
print("1.Add")
print("2.Substract")
print("3.Multiply")
print("4.Divide")
print("5.Square")
print("6.Power")
print("7.Square root")
print("8.Quit")
while True:
    option = input("enter add or substract multiply divide quit: ")
    if option == 8:
        break
    elif option == 1:
        number1 = float(input("enter the first number: "))
        number2 = float(input("enter the second number: "))
        print(number1 + number2)
    elif option == 2:
        number1 = float(input("enter the first number: "))
        number2 = float(input("enter the second number: "))
        print(number1 - number2)
    elif option == 3:
        number1 = float(input("enter the first number: "))
        number2 = float(input("enter the second number: "))
        print(number1 * number2)
    elif option == 4:
        number1 = float(input("enter the first number: "))
        number2 = float(input("enter the second number: "))
        print(number1 / number2)
    elif option == 5:
        number1 = float(input("enter the first number: "))
        print(number1**2)
    elif option == 6:
        number1 = float(input("enter the first number: "))
        number2 = float(input("enter the second number: "))
        print(number1 ** number2)
    elif option == 7:
        number1 = float(input("enter the number: "))
        print(number1 ** 0.5)
    else:
        print("Invalid input")
print("EXIT")
