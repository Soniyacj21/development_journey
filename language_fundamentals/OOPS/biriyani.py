class Biriyani:
    title:str
    category:str
    price:int
    def set_biriyani(self,title,category,price):
        self.title=title
        self.category=category
        self.price=price
    def display(self):
            print(self.title,self.category,self.price)
veg_biriyani=Biriyani()
veg_biriyani.set_biriyani("Malabari dum","Veg",155) 

non_veg=Biriyani()
non_veg.set_biriyani("Pakistani biriyani","Non veg",190)

veg_biriyani.display()
non_veg.display()          