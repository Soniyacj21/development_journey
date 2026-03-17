numbers=[1,10,11,12,13,13,13,15,8,10]
odd=0
even=0
for i in numbers:
    if i%2==0:
        odd+=1
    else:
        even+=1
print("Positive list ",odd)   
print("Negative list ",even)   
 
