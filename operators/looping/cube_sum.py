n=int(input("Enter Number :"))
sum=0
while(n!=0):
    last_digit=n%10
    cube=last_digit**3
    sum=sum+cube
    n=n//10
print("sum is",sum) 


