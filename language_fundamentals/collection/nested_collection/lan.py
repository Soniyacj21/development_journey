languages=["thamil","malayalam","kannada","telungu","kannada","telungu","thamil","malayalam","thamil","malayalam"]
lan_count={l:languages.count(l) for l in languages}
lan_list=[[v,k] for k,v in lan_count.items()]
lan_sort=(sorted(lan_list,reverse=True) [0])
print(lan_sort)