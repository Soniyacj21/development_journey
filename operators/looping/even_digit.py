n=int(input("Enter Number :"))
while(n!=0):
    last_digit=n%10
    if last_digit%2==0:
        print("Even number",last_digit)
    n=n//10    