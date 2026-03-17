#in shallow copy it copy the list
#copy the outer object

arun=[ "red","green","blue"]
hari=arun.copy()#shallow copy diff object 
print(arun)
print(hari)
print(arun is hari)