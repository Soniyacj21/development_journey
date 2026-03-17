numbers=[-1,-1,10,11,12,13,-13,-13,-15,8,10]
positive=[]
negative=[]
for n in numbers:
    if n>0:
        positive.append(n)
    elif n<0:
        negative.append(n)
print("Positive list ",positive)   
print("Negative list ",negative)   
 
