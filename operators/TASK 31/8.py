from copy import deepcopy
data={
    "mark": [10, 20, 30]
}
print(data)
copy_data = deepcopy(data)
copy_data["mark"][0] = 100
print(data)
print("Copy:", copy_data)
