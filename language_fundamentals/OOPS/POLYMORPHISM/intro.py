"""
Polymorphism:many forms
   method overloading: within a class same method name with differnt number of parameters
   method overriding : child classs redefine the methods already defined in the parent class
                       when it needs if the child class need the same definition of the parent class
"""

# #METHOD OVERLOADING

# class cal:
#     def add(self,n1,n2):
#         return n1+n2
#     def add(self,n1,n2,n3):
#         return n1+n2+n3
#     def add(self,n1,n2,n3,n4):
#         return n1+n2+n3+n4
# cla_instance=cal()
# print(cla_instance.add(10,20,30,40)) #only excecute the last method
# print(cla_instance.add(10,10))#error
# print(cla_instance.add(10,20,30))#error


#METHOD OVERRIDING

class Parent:
    def vehicle(self):
        print("passion pro")
    def car(self):
        print("BMW")
class Child(Parent):
    def vehicle(self):   
        print("gorilla")  
    def car(self):
        print("walt")       
chiil_instance=Child()
chiil_instance.vehicle()
chiil_instance.car()


