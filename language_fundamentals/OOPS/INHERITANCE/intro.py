"""
INHERITANCE

mechanism of child class accessing parent class attributes  and methods

"""
#SINGLE INHERITANCE

class Parent:
    def house(self):
        print("parent class method")
class Child(Parent):    # child inherit parent    
    def mobile(self):
        print("child class method")
child_instance= Child()
child_instance.mobile()
child_instance.house()           

#MULTI LEVEL INHERITANCE

class Grandparent:
    def properties(self):
        print("grand parent properties method")
class Parent(Grandparent):
    def house(self):
        print("parent house method")
class Child(Parent):
    pass                
child_instance=Child()
child_instance.house()
child_instance.properties()

#MULTIPLE INHERITANCE

class Father:
    def coaching_skill(self):
        print("coaching skill")
class Mother:
    def cooking_skill(self):
        print("cooking  skill")
class Child(Father,Mother):
    pass        
child_instance=Child()
child_instance.coaching_skill()
child_instance.cooking_skill()

