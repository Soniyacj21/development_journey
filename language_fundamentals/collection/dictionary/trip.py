manali={
    "Anu":1000,
    "Manu":200,
    "Dijo":9000,
    "aksah":0,
    "vipin":100,
    "subin":0,
} 
totla_exp=0

for val in manali.values():
    totla_exp+=val
print("Total exp",totla_exp)
individual=round(totla_exp/len(manali))
print("individal",individual)   

spend_wise={}
for k,v in manali.items():
    payment=individual-v
    spend_wise[k]=payment
print(spend_wise)    