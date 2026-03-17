n=(1,2,5,3,7,8,9,5)
num=()
for i in range(1,len(n)):
    if i%2==0:
        num+=(i,)
print(num)    