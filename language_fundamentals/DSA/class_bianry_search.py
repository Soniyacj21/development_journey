class Binarysearch:
    def search(self,arr,element):
        low=0
        upp=len(arr)-1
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
        return is_present 
search_instance=Binarysearch()
arr=[10,20,30,11]   
element=200
print(search_instance.search(arr,element))   