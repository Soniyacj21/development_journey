cholesterol = int(input("Enter cholesterol level: "))
if cholesterol < 200:
    print("Desirable")
elif cholesterol <= 239:
    print("Borderline High")
else:
    print("High Cholesterol")
