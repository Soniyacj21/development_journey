# def amstrong(n):
#     num=n
#     length=len(str(n))
#     result=0
#     while(n!=0):
#         digit=n%10
#         expo=digit**length
#         result=result+expo
#         n=n//10

#     if result==num:
#      print("amstrong")
#     else:
#      print("not")
# amstrong(153)                

# n=int(input("Enter Number :"))
# number=n
# result=0
# length=len(str(n))
# while(n!=0):
#     digit=n%10
#     expo=digit**length
#     result=result+expo
#     n=n//10
# if result==number:
#     print(number,"amstrong") 
# else:
#     print(number,"not amstrong")       


class amstrong:
  def  ams(self,n):
    num=n
    result=0
    length=len(str(n))

    while(n!=0):
      d=n%10
      expo=d**length
      result=result+expo
      n=n//10
    if num==result:
      print("yes")
    else:
      print("not")  
insta=amstrong()
insta.ams(163)      

