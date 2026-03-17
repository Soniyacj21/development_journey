# Using float to read input from the user based on the input that used

rating =float(input("Eneter rating :"))
if rating<4.0:
    print("Unsatisfied")
elif rating>=4.0 and rating<4.5:
    print("Neutral")
else:
    print("Satisfied")        