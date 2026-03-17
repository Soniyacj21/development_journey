arr=[12,20,30,40,55]
low=0
upp=len(arr)-1
element=int(input("Enter element to search:"))
is_present=False
while (low<=upp):
    mid=(low+upp)//2
    if (arr[mid]==element):
        is_present=True
        break
    elif (element<arr[mid]):
            upp=mid-1
    elif (element>arr[mid]):
         low=mid+1 
print(is_present)                