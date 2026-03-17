bp=int(input("Enetr Blood Pressure :"))
if bp<120:
    print("NORMAL")
elif bp<130:
    print("ELEVATED")   
elif bp<140:
    print("High BP Stage 1")   
else:
    print("High BP Stage 2")   
       