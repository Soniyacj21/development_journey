bmi=float(input("Enter bmi :"))
if bmi<18.5:
    print("UNDER WEIGHT")
elif bmi>=18.5 and bmi<25:
    print("NORMAL WEIGHT")  
elif bmi>=25 and bmi<30:
    print("OVER WEIGHT")
else:
    print("OBESE")        