class Shape:
    def area(self):
        print("area of the shape")
class Square(Shape):
    def __init__(self,side):
        self.side=side
    def area(self):
        print("area of sqare :",self.side**2)
class Rectangle(Shape):
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        print("area of reactangle :",self.l*self.b)  
                
sq_instance=Square(4)
sq_instance.area() 
rec_instance=Rectangle(4,5)
rec_instance.area()
           
            