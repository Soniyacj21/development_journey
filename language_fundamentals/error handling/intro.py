"""
Run time error: division  by zero,filenotfount,index out of range ,key error

BLOCK ERROR 
-----------------
Try:
   doubtful code
Except:
    handling code
-----------------    
Finally:
    cleanup code
----------------

KEY WORDS

raise : creating custom error
 
assert :

"""

# list=[10,20,30,20,60,10]
# index=int(input("Enter position: "))
# try:
#     print(list[index])
# except Exception as e:
#     index=int(input("Enter position: "))
#     try:
#          print(list[index])
#     except Exception as e:
#        index=int(input("Enter position: "))
#        print(list[index])

# finally:   
#  print("databae commit")
#  print("file write")    



# age=int(input("Enter age :"))
# if age>18:
#    raise Exception("Invalid age")
# else:
#    print("Access granted") 


password=input("Enter password :")
if len(password)<6:
   raise Exception("password invalid")
else:
   print("successfull")