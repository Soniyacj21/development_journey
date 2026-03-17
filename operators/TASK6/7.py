screen_hours = float(input("Enter screen time : "))

if screen_hours < 2:
    print("Healthy Usage")
elif screen_hours <= 5:
    print("Moderate Usage")
else:
    print("Excessive Usage")
