type = input("Enter triangle type : ")

match type:
    case 'e':
        print("Equilateral")
    case 'i':
        print("Isosceles")
    case 's':
        print("Scalene")
    case _:
        print("Invalid input")
