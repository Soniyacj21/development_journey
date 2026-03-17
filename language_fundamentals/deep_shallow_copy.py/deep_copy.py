# in nested collection shallow copy never copy the inner object means the dict it only copy the list
# in deep copy it copy the inner and outer object

from copy import deepcopy
arun=[
    {"meal_type":"braek fast","meal":"dosa"},
    {"meal_type":"braek fast","meal":"oats"},
    {"meal_type":"braek fast","meal":"dosa"},
]
hari=deepcopy(arun)  #it copy the inner dict and outer list
hari[0]["meal"]="idly"
print(arun)
print(hari)