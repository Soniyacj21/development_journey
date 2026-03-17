numbers=[10,20,30,40,50,40,10,30,90]
st=set()
for num in numbers:
    num_count=numbers.count(num)
    if num_count>1:
        st.add(num)
print(st)        

food={"dosa","noodles","idly","biriyani","tea","cofee","juice"}
fav_food={"noodles","juice"}
print(food.difference(fav_food))