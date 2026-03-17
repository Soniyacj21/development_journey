products = [
    [1, "iPhone 15", "Apple", "Electronics", 79999, 120],
    [2, "Galaxy S24", "Samsung", "Electronics", 74999, 150],
    [3, "MacBook Air M2", "Apple", "Electronics", 114999, 80],
    [4, "Air Jordan Shoes", "Nike", "Footwear", 12999, 200],
    [5, "Noise Smartwatch", "Noise", "Accessories", 2999, 300],
    [6, "HP Pavilion Laptop", "HP", "Electronics", 65000, 60],
    [7, "Levi's Jeans", "Levi's", "Clothing", 2499, 250],
    [8, "Boat Rockerz 450", "Boat", "Accessories", 1499, 500]
]

# 1. display all product names
name=[lst[1] for lst in products ]
print(name)

# 2. product with the highest price
height_price=max([lst[4] for lst in products])
height_price_list=[lst[1] for lst in products if lst[4]==height_price]
print(height_price_list)

# 3. display electronics products
product_electronics=[lst[1] for  lst in products if lst[3]=="Electronics"]
print(product_electronics)

# 4. display products where the brand is Apple
brand_apple=[lst[1] for  lst in products if lst[2]=="Apple"]
print(brand_apple)

# 5. which category has most products
all_category=[c[3] for c in products]
count={c:all_category.count(c) for c in all_category }
cat_list=[[v, k] for k, v in count.items()]
print(sorted(cat_list,reverse=True)[0])

# 6. product with maximum stock
max_stock=max([lst[5] for lst in products])
height_stock_list=[lst[1] for lst in products if lst[5]==max_stock]
print(height_stock_list)

# 7. list all categories
all_category=[lst[3] for lst in products]
print(all_category)