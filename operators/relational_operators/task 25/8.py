fr=open("operators\\relational_operators\\task 25\\test2.txt","r")
count = 0
order = [l.rstrip("\n") for l in fr]
for line in order:
    count += len(line.split())
print("Number of words:", count)

