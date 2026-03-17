word1=input("enter word1:")
word2=input("enter word2:")
word1_len=len(word1)
word2_len=len(word2)
if word1_len>word2_len:
    print(word1[word2_len:])
elif word2_len>word1_len:
    print(word2[word1_len:])
    #for i in range(0,i):



