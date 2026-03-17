#perfect number
#sum of divisores of a number
n=int(input("Enter number :")) #6
sum=0
for i in range(1,n):#1,2,3,4,5
    if n%i==0: #1,2,3
        sum=sum+i #1+2+3
print("perfect number"if n==sum else"not perfect")        