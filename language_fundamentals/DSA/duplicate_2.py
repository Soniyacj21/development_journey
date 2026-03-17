list1=[11,13,15,14]
list2=[11,14,16,17]

# for i in list1:
#         if i in list2:
#             print(i)

set11=set(list1)
set22=set(list2)
print(set11.intersection(set22))



def duplicate(lst1, lst2):
    lst1.sort()
    lst2.sort()

    p1 = 0
    p2 = 0

    while p1 < len(lst1) and p2 < len(lst2):
        if lst1[p1] == lst2[p2]:
            print(lst1[p1])
            p1 += 1
            p2 += 1
        elif lst1[p1] < lst2[p2]:
            p1 += 1
        else:
            p2 += 1


list1 = [10, 20, 30, 40]
list2 = [20, 40, 50, 60]

duplicate(list1, list2)
                  
    

       

# dulpicate([11,13,15,14],[11,14,16,17])