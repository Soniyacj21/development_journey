# if need to print a particula vlaue place that condion based on the display value
num =int(input("Enter number :"))
if num %15==0:
    print("FIZZBUZZ")
elif num%5==0:
    print("BUZZ")   
elif num%3==0:
    print("FIZZ")    
else:
    print("Invalid...")     
