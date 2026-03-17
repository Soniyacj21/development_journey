# Leap year or not based on century year

year=int(input("enter year :"))
if (year%100 ==0 and year%400==0) or(year%100!=0 and year%4==0): # century is leap year and non century year is leap year
    print(year,"is leap Year")
else:
    print(year,"is not a leap Year")    