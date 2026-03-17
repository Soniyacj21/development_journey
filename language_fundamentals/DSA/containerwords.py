# source="traviduxtechnology"
# target="vridautx"
# for c in target:
#     if c in source:



class containerword:
    def solution(self,source:str,target:str):
        present=True
        for c in target:
          if c not in source:
             present=False
             break
        return present
word=containerword()
print(word.solution("traviduxtechnology","vridautx"))  

s=[10,20,30,40]
t=[20,40,10]
s1=set(s)
s2=set(t)
print(s2.issubset(s1))