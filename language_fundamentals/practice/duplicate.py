# def dupil(arr):
#     arr.sort()
#     prv=0
  
#     for prv in range(len(arr)-1):
#         next=prv+1
#         diff=arr[next]-arr[prv]
#         if diff==0:
#          print(arr[prv])
# dupil([11,23,11,23,33])          

class dup:
   def dupil(self,arr):
    arr.sort()
    prv=0
    for prv in range(len(arr)-1):
        next=prv+1
        diff=arr[next]-arr[prv]
        if diff==0:
         print(arr[prv])
insta=dup()
insta.dupil([11,22,11,33,22])  


arr=[12,44,22,33,22]
p=0
for p in range(len(arr)-1):
  n=p+1
  diff=arr[n]-arr[p]
  if diff==0:
    print(arr[p])




