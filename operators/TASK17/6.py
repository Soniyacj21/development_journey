def largset(n1,n2,n3):
   if n1>n2 and n1>n3:
    return n1
   elif n2>n3 and n2>n1:
     return n2
   else:
     return n3
print(largset(9,14,13))  