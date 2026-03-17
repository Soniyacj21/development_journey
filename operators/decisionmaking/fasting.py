sugar_level=int(input("Enter Fasting Blood sugar : "))
if sugar_level<100:
    print("NORMAL")
elif sugar_level<125:
    print("PREDIABETS") 
else:
    print("DIABETS")       