fr=open("language_fundamentals\\file\\orders.txt","r")
# order=[]
# for l in fr:
#     order.append(l.rstrip("\n"))
# print(order)    

order=[l.rstrip("\n") for l in fr]
print(order)
order_count={l:order.count(l) for l in order}
print(order_count)