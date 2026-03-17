word="the quick brown fox jumps over lazy dog"
alpabets="abcdefghijklmnopqrstuvwxyz"
is_pangram=True
for ch in alpabets:
    if word.find(ch)==-1:
        is_pangram=False
        break
print(is_pangram)    
