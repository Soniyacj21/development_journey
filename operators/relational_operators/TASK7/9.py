shape = input("Enter shape : ")

match shape:
    case 'c': print("Circle")
    case 'r': print("Rectangle")
    case 's': print("Square")
    case _:   print("Invalid input")
