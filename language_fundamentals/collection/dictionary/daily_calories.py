daily_caloreis={
    "sun":1200,
    "mon":1900,
    "tue":2900,
    "wed":2000,
    "thu":1800,
    "fri":1900,
    "sat":2000,
}
total=0
for key in daily_caloreis:
    print(key,daily_caloreis[key])

    total+=daily_caloreis[key]
print(total)    

avr_calery=total/len(daily_caloreis)
print(avr_calery)
