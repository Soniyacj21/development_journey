from csv import DictReader
fr=open("language_fundamentals\\file\\tips.csv")
data=list(DictReader(fr))
print(data)
day_wise_tips={}
for t in data:
    tip=float(t.get("tip"))
    day=t.get("day")
    if day in day_wise_tips : 
        day_wise_tips[day]+=tip
    else:
        day_wise_tips[day]=tip
# print(day_wise_tips)            

#day with hoghtest revenue
total_revenu={}
for r in data:
    total_bill=float(r.get("total_bill"))
    day=r.get("day")
    if day in total_revenu:
        total_revenu[day]+=total_bill
    else:
        total_revenu[day]=total_bill
print(total_revenu)            
# male or female tips who give more tip
sex_wise_count={}
for t in data:
    tip=float(t.get("tip"))
    sex=t.get("sex")
    if sex in sex_wise_count:
        sex_wise_count[sex]+=tip
    else:
        sex_wise_count[sex]=tip
print(sex_wise_count)        

