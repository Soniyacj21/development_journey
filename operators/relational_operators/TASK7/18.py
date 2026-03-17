day = int(input("Enter day number: "))

if day >= 1 and day <= 5:
    print("Working day")
elif day == 6 or day == 7:
    print("Weekend")
else:
    print("Invalid")
