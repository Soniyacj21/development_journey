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
    case "%":
        print(num1 % num2, "mod")
    case "**":
        print(num1 ** num2, "expo")
    case "//":
        print(num1 // num2, "floor div")
    case _:
        print("invalid")
