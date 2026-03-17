ch = input("Enter a character: ")

match ch:
    case c if c.isupper():
        print("Uppercase")
    case c if c.islower():
        print("Lowercase")
    case _:
        print("Invalid input")
