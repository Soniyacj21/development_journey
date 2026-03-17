temp=float(input("Enter Body Temperature :"))
if temp<36:
    print("Low body temperature")
elif temp>=36 and temp<=37.5:
    print("Normal")   
else:
    print("Fever")     