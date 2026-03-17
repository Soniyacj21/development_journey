age = int(input("Enter age: "))

match age:
    case a if a >= 60:
        print("Eligible for senior citizen benefits")
    case _:
        print("Not eligible")
