v_coupon = "AED100"

coupon = input("Enter coupon code: ")

if coupon == v_coupon:
    amount = int(input("Enter cart amount: "))
    if amount >= 1000:
        print("Coupon applied")
    else:
        print("Minimum purchase not met")
else:
    print("Invalid coupon")
