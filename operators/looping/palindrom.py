n=int(input("Enter Number :"))#123
number=n
result=0
while(n!=0):
    digit=n%10 #3,2,1
    result=result*10+digit # 0*10+3=3 ,3*10+2=32 ,32*10+1=321
    n=n//10
if result==number:
    print(number,"is palindrom")    
else:
    print(number,"not palindrom")    