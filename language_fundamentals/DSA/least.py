"""sample input1:
    lst=[1,2,3,5]

    o/p => 4

sample input2:
    lst=[2,3,4,5]

    o/p => 1

sample input3:
    lst=[1,2,3,4,5]
    o/p=>6"""

# lst=[1,2,3,5,4]
# for i in range(1,len(lst)+1):
#     if i not in lst:
#         print(f"{i} is missing")
#         break         
# else:
#     print(len(lst)+1,"is missing")      # else only works when there is  no break 




# list=[1,3,2,5]

# prev=0
# next=prev+1

# list.sort()

# print(sorted_list)

# def missing_least_positive(arr):
#     arr.sort()
#     prev=0
#     next=prev+1
#     while(prev<=len(arr)-2):
#         diff=arr[next]-arr[prev]
#         if diff !=1:
#             print(arr[prev]+1,"is missing")
#             break
#         prev+=1
#         next=prev+1
# missing_least_positive([1,3,5,4])

# def missing_least_positive(arr):
#     arr.sort()
#     prev=0
    
#     for prev in range(0,len(arr)-1):
#           next=prev+1
#           diff=arr[next]-arr[prev]
#           if diff !=1:
#             print(arr[prev]+1,"is missing")
#             break
#     else:
#            print(arr(-1)+1)
# missing_least_positive([1,3,5,4])



