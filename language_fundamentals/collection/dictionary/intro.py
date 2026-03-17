"""
 DICTIONARY
     
      dictionary={key:value,.....}
      accessing values using key

      METHODS

      class dict:
           def keys(self):return all values
           def values(self): return all  values
           def items(self):return key and values
           def get(self,key):get values for a key.Never hit error for invalid key return None
           def pop(self,key): remove value 


"""

phone={"name":"iphone","colour":"white","price":50000}
print(phone["colour"])

phone["price"]=60000
print(phone)

for key in phone.keys():
    print(key)
print("\n")
for val in phone.values():
    print(val)
    
print(phone.keys())  
print(phone.values())      

for k,v in phone.items():
   print(k,v)

print(phone.get("colour"))
print(phone.get("email"))  #return None if no key exists 
print(phone.get("email","dhjsh@gmail.com")) #if no key exist it return the value
print(phone.pop("name"))
print(phone)



phone["size"]=12 #Add
phone["price"]+=1000 #update
print(phone)