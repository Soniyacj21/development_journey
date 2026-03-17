bp=int(input("FASTING BLOOD SUGAR :"))
if bp<100:
    print("NORMAL")
elif bp<=125:
    print("PREDIABETES")    
else:
    print("DIABETES")   
       