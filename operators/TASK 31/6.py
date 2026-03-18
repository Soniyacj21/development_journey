from copy import deepcopy
list=[
    ["anu",25],
    ["manu",65],
    ["kavya",35],
]
print(list)

list_s_copy=list.copy()
list_copy=deepcopy(list)
list_s_copy[0][1]=100
print("shallow copy",list_s_copy)
list_copy[0][1]=90
print("deep copy",list_copy)