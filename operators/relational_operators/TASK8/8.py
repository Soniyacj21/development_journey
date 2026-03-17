valid_table = "10"

table = input("Enter table number: ")

if table == valid_table:
    food = input("Is food available? ")
    if food== "yes":
        print("Order placed")
    else:
        print("Item out of stock")
else:
    print("Invalid table number")
