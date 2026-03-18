from copy import copy
class Student:
    def mark(self,name):
        self.name=name
n=Student()
n.mark("anu")   
n1=copy(n) 

n1.name="kavya"
print(n.name)
print(n1.name) 