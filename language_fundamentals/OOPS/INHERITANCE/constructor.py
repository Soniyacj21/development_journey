class Language:
    def __init__(self,lname):
        self.lname=lname
    def display(self):
        print(self.lname)
class Framework(Language):
    def __init__(self,fname,lname):
        super().__init__(lname)
        self.fname=fname
    def display(self):
        super().display()  
        print(self.fname)
framework_instance=Framework("Python","Django")  
framework_instance.display()        

