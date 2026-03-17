color = int(input("Enter urine color scale: "))

if color <= 3:
    print("Well Hydrated")
elif color <= 6:
    print("Mild Dehydration")
else:
    print("Severe Dehydration")
