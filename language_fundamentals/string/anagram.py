word1="silent"
word2="listen"
angram=True
for ch in word1:
   # for ch in word2:
        if word1.find(ch)==-1:  # if word1.find(ch)==word2.find(ch):
            angram=False
            break
print(angram)            
