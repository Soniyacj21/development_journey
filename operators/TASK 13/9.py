num1=int(input("Enter number1 :"))
num2=int(input("Enter number2:"))
operator=input("Enter operator:")
match operator:
    case "+":
        print(f"addition {num1+num2}")    
    case "-":
        print(f"subtraction {num1-num2}")
    case "*":
        print(f"multiplication {num1*num2}")
    case "/":
        print(f"division {num1/num2}")
    case _:
        print("invalid")

        
               

