minutes = int(input("Enter exercise minutes: "))

if minutes < 30:
    print("Insufficient Exercise")
elif minutes <= 60:
    print("Good Exercise")
else:
    print("Intense Exercise")
