class Student:
    name:str
    roll:str
    course:str
    def __init__(self,name,course,roll):
        self.name=name
        self.course=course
        self.roll=roll
    def display(self):
        print(self.name,self.course,self.roll)
student_instance=Student("anu","python",12)
student_instance.display()        

