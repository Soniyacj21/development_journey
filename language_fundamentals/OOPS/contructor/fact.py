class Factorial:
    def solution(self,num):
        i=1
        fact=1
        while (i<=num):
          fact=fact*i
          i+=1
        return fact
fact_instance=Factorial()  
print(fact_instance.solution(5) )

