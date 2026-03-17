n=int(input("Enter Number :"))
number=n
result=0
while(n!=0):
    digit=n%10 
    result=result*10+digit 
    n=n//10
if result==number:
    print(number,"is palindrom")    
else:
    print(number,"not palindrom")    