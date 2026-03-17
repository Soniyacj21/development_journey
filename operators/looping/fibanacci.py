pre=0
cur=1
print(pre)
print(cur)
for i in range(1,5):
    next=pre+cur
    print(next)
    pre=cur
    cur=next
