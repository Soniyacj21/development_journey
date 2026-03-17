"""
class list:
    def append(self,object) add object at the end of the list
    def insert(self,idex,object) add object at specified index
    def pop(self,index=-1) remove and return specified element at index
    def remove(self,object) remove the 1st occurance of the object
    def count(self,object) frequency of object
    def copy(self,object) 
    def sort(self,reverse=False) sort in ascending order
    def reverse()
    def extent(self,iterable)
"""
colurs=["red","green","blue","red"]
colurs.append("black")
print(colurs)

colurs.insert(2,"violet")
print(colurs)

removed=colurs.pop(3) #store the removed object for later use
colurs.pop() # Default -1
print(colurs)

removed=colurs.remove("green")
print(colurs)
 
# removed=colurs.remove("orange")  value error occure
# print(colurs)

print(colurs.count("red"))
# mycolours=colurs : pointing to the same object

mycolours=colurs.copy()  # pointing to  different object
print(mycolours)


#is operator :compare the memory location
#== opertor : compare the values
mcolours=colurs

print(colurs is mycolours) #diff object  ,compare memory location
print(colurs is mcolours)  # same object  compare

print(colurs == mycolours) #compare values


#SORT() 
numers=[100,250,350,110,550,290]  
numers.sort() #Ascending order
print(numers)
numers.sort(reverse=True) #descending order
print(numers)

#REVERSE
numers.reverse()
print("Reversed int",numers) #reverse integers
print("Reversed string",colurs) #reverse string alpabetic order

#EXTEND
ext_colors=['yellow','white']

# colurs.append(ext_colors) append list inside the actual list
# print(colurs)

colurs.extend(ext_colors) #add list elemnts inside the same list
print(colurs)


