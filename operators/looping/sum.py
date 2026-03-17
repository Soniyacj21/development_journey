#sum of the number from 1 to particular number
n=int(input("Enter Number :"))
i=1
sum=0
while(i<=n):
    sum=sum+i
    i+=i
print("Sum of",n,"is",sum)    
