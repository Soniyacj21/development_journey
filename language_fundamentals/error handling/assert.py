"""
-> for debug
syntax
     assert condition message
     if condition is false then the assert message hit

"""
# def cube(n):
#     cube=n**3
#     return cube
# assert cube(2)==8 ,"test case1 failed "
# assert cube(3)==29,"test case2 failed"  #invalid condition
# print("completed")


def max_two(n1,n2):
 result=1
 if n1>n2:
        return n1
 else:
        return n2
        return result
assert max_two(10,20)==10 ,"tast case1 failed"
assert max_two(20,30)==30 ,"tast case2 failed"
print("completed")