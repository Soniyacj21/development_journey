word="racecar"
ch_count={c: word.count(c)  for c in word}
print(ch_count)


non_recursive={ c for c in word  if word.count(c)==1}
print(non_recursive)

count_2={c:word.count(c)  for c in word if word.count(c)>=2}
print(count_2)