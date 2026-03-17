"""
class set:
    def add(self,value):add value into the the set without considering index
    def union(self,)
    def intersection(self)
    def difference(self)
    def issuperset()
    def issubset()

"""
st={10,20,40,30}
colours={"red","green","blue","green"}
print(st)
print(colours)
for n in st:
    print(n)
for c in colours:
    print(c)    

# ADD()

colours.add("yellow")
print(colours)    

# print(dir(set)) 
#UNION

set_A={10,20,30,50}
set_B={20,50,60,80}
union_set=set_A.union(set_B)  #duplicate removed
print(union_set)

#intersection
inter_set=set_A.intersection(set_B)  #dupliacte allowed
print(inter_set)

#DIFFERNCE
diff_set=set_A.difference(set_B) #remove values from A wich hold the same value in B
print(diff_set)


#superset
set1={50,10,70,20,30.40}
set2={40,10,30}
print(set1.issuperset(set2))
print(set2.issubset(set1))