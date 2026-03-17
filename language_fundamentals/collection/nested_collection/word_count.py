word=" python programming programming is simple"
words=word.split()
count={w:words.count(w) for w in words}
print(count)