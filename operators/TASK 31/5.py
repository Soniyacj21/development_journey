from copy import deepcopy
list=[
    ["anu",25],
    ["manu",65],
    ["kavya",35],

]
list_copy=deepcopy(list)
list_copy[0][1]=90
print(list)
print(list_copy)