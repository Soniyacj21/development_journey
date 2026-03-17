# century year is  cheking by the last two digit if it is 0 then it is century year

year=int(input("Enter year :"))
if year%100 ==0:
    print(year,"is century Year")
else:
    print(year,"non century year")    