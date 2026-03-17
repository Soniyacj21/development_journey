crt_pin = "1234"
balance = 1000

pin = input("Enter PIN: ")

if pin == crt_pin:
    amount = int(input("Enter withdrawal amount: "))
    if amount <= balance:
        print("Withdrawal successful")
    else:
        print("Insufficient balance")
else:
    print("Incorrect PIN")
