num = int(input("Enter a number: "))

match num:
    case n if n < 0:
        print("Negative")
    case 0:
        print("Zero")
    case _:
        print("Positive")
