from csv import DictReader
fr=open("operators\\TASK 27\\move.csv")
data=DictReader(fr)
for c in data.fieldnames:
    print(c)
