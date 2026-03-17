class Linearsearch:
    def solution(self,arr,element):
        is_present=False
        for num in arr:
            if num==element:
                is_present=True
                break
        return is_present
linearsearch_instance=Linearsearch()   
arr=[10,30,20,10,30,60]
element=200 

print(linearsearch_instance.solution(arr,element))     