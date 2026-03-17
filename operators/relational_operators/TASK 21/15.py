dict={
    "n1":2,
    "n2":5,
    "n4":6,
    "n5":1
}
for key in sorted(dict, key=dict.get):
    print(key, ":", dict[key])
