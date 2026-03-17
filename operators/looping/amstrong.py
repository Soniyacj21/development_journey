#Amstrong Number

n=int(input("Enter Number :"))
number=n
result=0
length=len(str(n))
while(n!=0):
    digit=n%10
    expo=digit**length
    result=result+expo
    n=n//10
if result==number:
    print(number,"amstrong") 
else:
    print(number,"not amstrong")       
