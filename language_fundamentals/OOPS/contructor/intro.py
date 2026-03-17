"""
automatically invoked during object creation
initializing attributes

"""
class Mobile():
    def __init__(self,image,name,price,rating):
          self.image=image
          self.name=name
          self.price=price
          self.rating=rating
    def dispaly(self):
         print(self.image,self.name,self.price,self.rating)
mobile_instance=Mobile("Galaxy.png","Galaxy 220",32000,4.5)
mobile_instance.dispaly()