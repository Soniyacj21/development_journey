list=[4,3,6,7,2,4]  
list.sort()
print(list)
left=0
right=len(list)-1
cur_sum=0
sum=8
while list[left]<list[right]:
    cur_sum=list[left]+list[right]
    if cur_sum==sum:
            print(list[left],list[right])  
            left+=1
            right-=1  
    elif cur_sum>sum:
          right-=1
    elif cur_sum<sum:
         left+=1