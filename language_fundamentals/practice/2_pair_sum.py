# list=[4,3,6,7,2,4] 
# list.sort()
# l=0
# r=len(list)-1
# c_sum=0
# sum=8
# while list[l]<list[r]:
#     c_sum=list[l]+list[r]
#     if c_sum==sum:
#         print(list[l],list[r])
#         l+=1
#         r-=1
#     elif c_sum>sum:
#         r-=1
#     elif c_sum<sum:
#         l+=1


# list=[4,3,6,7,2,4]  
# list.sort()
# print(list)
# left=0
# right=len(list)-1
# cur_sum=0
# sum=8
# while list[left]<list[right]:
#     cur_sum=list[left]+list[right]
#     if cur_sum==sum:
#             print(list[left],list[right])  
#             left+=1
#             right-=1  
#     elif cur_sum>sum:
#           right-=1
#     elif cur_sum<sum:
#          left+=1

# def sum(list):
#     list.sort()
#     l=0
#     r=len(list)-1
#     sum=0
#     c_sum=8
#     while list[l]<list[r]:
#         c_sum=list[l]+list[r]
#         if c_sum==sum:
#             print(list[l],list[r])
#             l+=1
#             r-=1
#         elif c_sum<sum:
#             l+=1
#         elif c_sum>sum:
#             r-=1
# sum[1,2,4,5,6]   

class Sum:
    
 def sum(self,list):
    list.sort()
    l=0
    r=len(list)-1
    sum=8
    c_sum=0
    while l<r:
        c_sum=list[l]+list[r]
        if c_sum==sum:
            print(list[l],list[r])
            l+=1
            r-=1
        elif c_sum<sum:
            l+=1
        elif c_sum>sum:
            r-=1
inst=Sum()
inst.sum([1,2,4,6,7])