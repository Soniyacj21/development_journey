num1 = int(input("Enter number1 :"))
num2 = int(input("Enter number2:"))
operator = input("Enter operator:")
match operator:
    case "+":
        print(num1 + num2, "sum")
    case "-":
        print(num1 - num2, "diff")
    case "*":
        print(num1 * num2, "multiplication")
    case "/":
        print(num1 / num2, "division")
    case _:
        print("invalid")
