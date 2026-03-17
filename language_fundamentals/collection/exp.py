expense=[1200,2000,1000,1000,2100,3000,300,500,200,1000,200,2000]
print(expense)
for exp in expense:
    print(exp)

print(expense[3])

sum=0
for t in expense:
  sum+=t
print("toatl :",sum) 
print("average :",sum/len(expense)) 
