calories = int(input("Enter daily calorie intake: "))

if calories < 1500:
    print("Low Intake")
elif calories <= 2500:
    print("Balanced Intake")
else:
    print("Excess Intake")
