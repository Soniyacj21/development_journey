valid_roll = "10"

roll = input("Enter roll number: ")

if roll == valid_roll:
    marks = int(input("Enter marks: "))
    if marks >= 40:
        print("Pass")
    else:
        print("Fail")
else:
    print("Invalid roll number")
