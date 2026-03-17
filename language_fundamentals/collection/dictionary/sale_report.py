sales_report={
    "sun":32000,
    "mon":19000,
    "tue":29000,
    "wed":20000,
    "thu":18000,
    "fri":19000,
    "sat":20000,

}
total_sale=0
for key in sales_report:
    print(key,sales_report[key])

    total_sale+=sales_report[key]
print("total sale",total_sale)    
avg_sale=total_sale/len(sales_report)
print("avrage",avg_sale)
for key in sales_report:
    if sales_report[key]<avg_sale:
      print(key)
    