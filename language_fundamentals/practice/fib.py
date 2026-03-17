# p=10
# c=11
# print(p)
# print(c)
# for i in range(1,5):
#     n=p+c
#     print(n)
#     p=c
#     c=n

# def fib():
#     p=0
#     c=1
#     print(p)
#     print(c)
#     for i in range(1,5):
#         n=p+c
#         print(n)
#         p=c
#         c=n   
# fib()       
class fib:
    def fibn(self,num):
        p=0
        c=1
        print(p)
        print(c)
        for i in range (1,num):
            n=p+c
            print(n)
            p=c
            c=n
insta=fib()
insta.fibn(5)            
          
