def duplicate(arr):
    arr.sort()
    prev=0
    for prev in range(len(arr)-1):
        next=prev+1
        diff=arr[next]-arr[prev]
        if diff==0:
         print(arr[prev])
duplicate([11,13,15,11,17])
