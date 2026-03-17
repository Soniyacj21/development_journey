# list1=[11,23,33,42,56]
# list2=[33,24,65,34,76]
# for i in list1:
#     if i in list2:
#         print(i)

def dup(lst1,lst2):
    lst1.sort()
    lst2.sort()
    p1=0
    p2=0
    while p1<len(lst1) and p1<len(lst2):
        if lst1[p1]==lst2[p2]:
            print(lst1[p1])
            p1+=1
            p2+=1
        elif list1[p1]<list2[p2]:
            p1+=1
        else:          
            p2+=1
list1=[11,23,13,13,43]
list2=[12,43,42,23,54]
dup(list1,list2)            
