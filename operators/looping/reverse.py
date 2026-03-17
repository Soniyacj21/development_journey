word=input("Enter string :")#soniya
lenght=len(word)-1 #5
result=""
for i in range(lenght,-1,-1) : #0,1,2,3,4,5
    result=result+ word[i]
print(result)