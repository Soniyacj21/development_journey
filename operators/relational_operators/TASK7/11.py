num = int(input("Enter a number: "))

match num:
    case n if n > 100:
        print("Greater than 100")
    case _:
        print("Not greater than 100")
