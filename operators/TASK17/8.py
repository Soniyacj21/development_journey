def vowels(s):
    vowels="aeiouAEIOU"
    count=0
    for c in s:
      if c in vowels:
        count+=1
    return count
print(vowels("python program"))    
