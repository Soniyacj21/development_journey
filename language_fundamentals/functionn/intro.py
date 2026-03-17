""" FUNCTION
 SET OF STATEMENTS USED TO PERFORM A SPECIFIC TASK
 BUILT IN FUNTIONS  - PRINT(),LEN(),ROUND(),INPUT(),ORD(),RANGE() -builtins.py(defined in this)
 USER DEFINED FUNCTIONS

SYNTAX

CALLING
  FUNCTION_NAME(ARG1,ARG2,,,,,)

DEFINE
   DEF FUNCTION_NAME(PARAM1,PARAM2,,,):
          FUNCTION BODY

"""
#function with no parameter and no return value
def say_hi():
    print("Hi")
# say_hi()    


def say_morning():
    print("Good Morning")
# say_morning()    


#FUNCTION WITH PARAMETER AND NO RETURN VALUE
"""
def function_name(parm1,param2):
    function body
"""
def sum(n1,n2):
    sum=n1+n2
    print(f"sum :{sum}")
# sum(100,200)    

def cube(n):
    cube=n**3
    print(f"cube :{cube}")
# cube(3)  


def max_two(num1,num2):
    if num1>num2:   #print (num1 if num1>num2 else num2)
        print(f"{num1} is largest")
    else:
        print(f"{num2} is largest")    
# max_two(50,10)    

def last_digit_max(num1,num2):
    n1=num1%10
    n2=num2%10
    if n1>n2:
        print(num1)
    else:
        print(num2)  
# last_digit_max(36,70)          

#function with parameter and return value
def addition(n1,n2):
    result=n1+n2
    return result
# print("sum :",addition(10,20))

def smart_sub(n1,n2):
    if n1>n2:
     return n1-n2
    else: 
     return  n2-n1
# print(smart_sub(20,30))

def is_even(num):
    if num%2==0:
        return True
    else:
        return False
print(is_even(11))    

def is_odd(num):
    if num%2!=0:
        return True
    else:
        return False
print(is_odd(10))    



def is_positive(num):
    if num>0:
        return True
    else:
        return False
print(is_positive(-1))    

def is_zero(num):
    if num==0:
        return True
    else:
        return False
print(is_zero(0))    

def expo(base,pow=3):#defult value pow=3
    result=base**pow
    return result
print(expo(10,pow=4))# pow will work in pow=4 not in pow=3 


def calculator(n1,n2,op):
    if op=='+':
        return n1+n2
    elif op=='-':
        return n1-n2
    elif op=='*':
        return n1*n2
    elif op=='/':
        return n1/n2
print(calculator(20,30,'-'))    


def is_fibonacci(number): 
    is_fibo= False
    prev=0
    curr=1
    next=prev+curr
    while(next<=number):
      next=prev+curr
      prev=curr
      curr=next
      if next==number:
         is_fibo= True
         break
    return is_fibo
print(is_fibonacci(9))
print(is_fibonacci(3))


# pre=0
# cur=1
# print(pre)
# print(cur)
# for i in range(1,14):
#     next=pre+cur
#     print(next)
#     pre=cur
#     cur=next
