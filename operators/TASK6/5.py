liters = float(input("Enter daily water intake: "))
if liters < 2:
    print("Dehydrated")
elif liters <= 3:
    print("Adequate Intake")
else:
    print("Excess Intake")
