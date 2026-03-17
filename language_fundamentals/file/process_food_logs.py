fr=open("language_fundamentals\\file\\food_logs.txt","r")
food_loog=[]
for line in fr: #1,break_fast,idly,175,11-1-2025,hari
    data=line.rstrip("\n").split(",") #['1', 'break_fast', 'idly', '175', '11-1-2025', 'hari']
    print(data)
    log={"id":data[0],"meal_type":data[1],"name":data[2],"calorie":float(data[3]),"date":data[4],"owner":data[5]}
    food_loog.append(log)
print(food_loog)    