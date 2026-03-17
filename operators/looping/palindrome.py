word=input("Enter string :")
result=""
lenght=len(word)-1
for i in range(lenght,-1,-1):
    result=result+word[i]
if result==word:
    print("palindrom")
else:
    print("not")        