num=int(input("Enter Number :"))
i=1
sumodd=0
sumeven=0
while(i<=num):
    if i%2==0:
      sumeven=sumeven+i
    else:
       sumodd=sumodd+i
    i+=1
print("sum of even numbers :",sumeven)       
print("sum of odd numbers :",sumodd)       
     