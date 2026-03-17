heart_rate = int(input("Enter heart rate : "))

if heart_rate < 60:
    print("Low Heart Rate")
elif heart_rate <= 100:
    print("Normal")
else:
    print("High Heart Rate")
