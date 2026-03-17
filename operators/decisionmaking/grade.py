m1 =int(input("Enter mark1 :"))
m2 =int(input("Enter mark2 :"))
m3 =int(input("Enter mark3 :"))

total=m1+m2+m3
grace_mark= total*(2/100)
total_g=total+grace_mark
if total>140:
    print("A")
elif total>130:
    print("B")    
elif total>120 :
    print("C")
else:
    print("Fail")  
