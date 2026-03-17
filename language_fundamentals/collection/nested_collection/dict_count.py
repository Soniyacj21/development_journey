orders={"tea":15,"coffee":21,"dosa":34,"rice":67}
 
oreder_list=[[v,k] for k,v in orders.items()]
print(sorted(oreder_list,reverse=True))