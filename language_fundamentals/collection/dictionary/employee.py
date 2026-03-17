product={"id":101,"title":"Half girlfireind","price":1000,"avl_qty":10}
print(product["title"])
product["avl_qty"]+=10
print(product)

product["code"]="sk120"
print(product)

#check key exist or not
if "offer" in product:
    print("yes")
else:
    print("not")    
    

