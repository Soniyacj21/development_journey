from copy import deepcopy
dic={
   "student": {"anu":25},
}

deep_copy=deepcopy(dic)
deep_copy["student"]["anu"]=90
print("deep copy",deep_copy)