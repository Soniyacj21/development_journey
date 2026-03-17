account={"acccount_number":12344454,"holder_name":"Anu","balance":5000}
account["balance"]=+5000
if account["balance"]>2000:
    account["balance"]=-2000
else:
    print("insufficient amount")

if account["balance"] <1000:
    print("Low balance")
