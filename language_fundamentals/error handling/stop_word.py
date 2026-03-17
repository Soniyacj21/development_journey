fr=open("language_fundamentals\\error handling\\stop_words.txt","r")
def stop_word(sentence):
  stop_words=[line.rstrip ("\n")for line in fr]
  cleaned_word=[w for w in sentence.split(" ")if w not in stop_words]
  result=" ".join(cleaned_word)
  return result
sentence1="machine learning is a subset of AI"
sentence2="Django is one of the python framework"
# print(stop_word(sentence2))
assert stop_word(sentence1)=="machine learning subset AI","test case1 failed"
assert stop_word(sentence2)=="Django one python framework","tase case2 failed"
print("code accepted")    
