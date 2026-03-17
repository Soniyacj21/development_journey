# n=int(input("nu,ber:"))
# result=0
# num=n
# while(n!=0):
#     d=n%10
#     result=result*10+d
#     n=n//10
# if result==num:
#         print("yes")
# else:print("no")    
def p(n):
      r=0
      num=n
      while(n!=0):
            d=n%10
            r=r*10+d
            n=n//10
      if r==num:
            print("y")
      else:
            print("n")   
p(121)               

      