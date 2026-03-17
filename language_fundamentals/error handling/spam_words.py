def spam_words_count(sentence):
    fr=open("language_fundamentals\\error handling\\spam_words.txt")
    count=0
    spam_words=[line.rstrip("\n") for line in fr]
    words_in_message=[w for w in sentence.split(" ")if w  in spam_words]
    count=len(words_in_message)
    return count
sentence="you win free cash"
print(spam_words_count(sentence))

# assert spam_words_count(sentence)=="win free cash","test case1 faild"

print("code accepted")