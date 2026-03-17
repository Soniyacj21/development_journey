amount = float(input("Enter amount: "))
if amount > 5000:
    print("You get 20% discount.")
elif amount >= 2000:
    print("You get 10% discount.")
else:
    print("No discount.")
