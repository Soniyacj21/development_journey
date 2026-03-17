# STRING : sequence of charachters

# syntax
#   a="qwerty"
#   a='qwerty'
#   a="""qwerty"""

"""
OOPS: way of programming to bulit a real world entity into programming
class :plan,blueprint,template for craeting an objecet
    class class_name(arg):
         method
         

object:real world entityies    
      variabel_name=class_name()
       variable_name.method()

"""

# class person:
#     def sleep(self):
#         print("sleeping")
# method=person()
# method.sleep()        

"""
class str:
capitalize(self) =return capitalized version of the String
casefold(self) = return lower case version of the string
index(self,substr)= return index of the substr .if same substr exist more than 1 it print the 1st index of the substr(return error if no substr exist)
find(self,substr)=return index of the substr from 1st .if same substr exist more than 1 it print the 1st index of the substr(return -1 if no substr exist)
rfind(self,substr)=return index of the substr from last .if same substr exist more than 1 it print the last index of the substr(return -1 if no substr exist)
count(self,substr)=return number of times substr appears,return 0 if invalid
isalpha()=return true if the str object is alphabet
isdigit()=return true if the str object is digit
isalnum()=return true if the str object is alphanumeric
startswith(self,prefix)= return true if the str starts with prefix
endsswith(self,suffix)= return true if the str ends with suffix
strip(self)=remove space from both sides of the string
lstrip(self)=remove space from left side of the string
rstrip(self)=remove space from right side of the string

"""

name="SOniyaoosoniyaoO1o"
print(name.capitalize())
print(name.casefold())
print(name.index("o"))
# print(name.find("o"))
print(name.rfind("o"))
print(name.isalpha())
print(name.isdigit())
print(name.isalnum())
print(name.startswith("so"))
print(name.endswith("o"))
# print(f"left{name.strip()}right ") #remove space
# name1="\nsoniya\t"
# print(name1.strip("\n")) #remove specific character
# print(name1.lstrip("\n")) #remove specific character from left
# print(name1.rstrip("\n")) #remove specific character from right

# text="jmncxcndkjs2jkjxc1kjk"
# for ch in text:
#     if ch.isdigit():
#      print(ch)

# #STRING : once a string defined then can't change -immutable

# word="weieio##jkplan**fjdfkkdfglkth2ffgnk1bike"
# alpha_count=0
# digt_count=0
# sp_count=0
# for ch in word:
#  if ch.isalpha():
#     alpha_count+=1
#  elif ch.isdigit():
#    digt_count+=1
#  elif not ch.isalnum():
#    sp_count+=1
# print(f"alphabets count :{alpha_count}")
# print(f"dogit count :{digt_count}")
# print(f"spaecial character:{sp_count}")
   


# """
# METHODS IN CLASS

# print(dir(str))
# print(dir(int))
# """   
# print(dir(str))