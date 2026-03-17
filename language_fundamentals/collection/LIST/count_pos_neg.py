numbers=[-1,-1,10,11,12,13,-13,-13,-15,8,10]
positive=0
negative=0
for n in numbers:
    if n>0:
        positive+=1
    elif n<0:
        negative+=1
print("Positive list ",positive)   
print("Negative list ",negative)   
 
