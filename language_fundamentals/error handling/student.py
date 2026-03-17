"""
Create a program that:
Takes student name
Takes course fee
Takes amount paid
Raise error if:
Fee is negative
Paid amount is negative
Paid amount is greater than fee
Handle invalid input
Always print "Registration Process Finished" using finally"""
try:
 name=input("Enter name :")
 fee=int(input("Enter course fee :"))
 paid=int(input("amount paid :"))
 if fee<0:
    raise Exception("invalid")
 if paid<0:
    raise Exception("invalid amount")
 if paid>fee:
    raise Exception("Paid amount is greater than fee")
except Exception as e:
   print(e)
finally:
   print("Registration Process Finished")