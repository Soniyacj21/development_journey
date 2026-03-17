"""
LIST OF LIST
"""
social_media=[
    [1,"good morning",500,400,"Anu"],
    [2,"good morning",100,300,"Arun"],
    [3,"good morning",800,900,"Adhi"],#2 3
    [4,"good morning",100,600,"Ammu"],
    [5,"good morning",800,100,"Ahalya"],
]
print(social_media)
print(social_media[2][3])

fb_view=[ lst[2] for lst in social_media]      
print(fb_view)
for lst in social_media:
    print(lst[4])

insta_view=[ lst[3] for lst in social_media]      
print(insta_view)

name=[ lst[0] for lst in social_media if lst[4]=="Ammu"]
print(name)

max_fb = max(lst[3] for lst in social_media)
max_fb_name = [lst[4] for lst in social_media if lst[3] == max_fb]
print(max_fb_name)

max_fb = min(lst[3] for lst in social_media)
max_fb_name = [lst[4] for lst in social_media if lst[3] == max_fb]
print(max_fb_name)


movies = [
    [1, "K.G.F: Chapter 1", "Yash", "Kannada", 8.2, 1234567],
    [2, "K.G.F: Chapter 2", "Yash", "Kannada", 8.3, 678900],
    [3, "K.G.F: Chapter 3", "Yash", "Kannada", 9.5, 456789], # Anticipated
    [4, "Salaar: Part 1 – Ceasefire", "Prabhas", "Telugu", 6.5, 45678567],
    [5, "Pushpa 2: The Rule", "Allu Arjun", "Telugu", 10.0, 1234567], # Hype Rating
    [6, "Aavesham", "Fahadh Faasil", "Malayalam", 7.9, 1234567]
]

# display all movie title
all_movies=[lst[1] for lst in movies]
print(all_movies)

# movie with top rating
top_rating=max([lst[4]for lst in movies])
name=[lst[1] for lst in movies if lst[4]==top_rating]
print(name)

# display kannada movies
kannada=[lst[1] for lst in movies if lst[3]=="Kannada"]
print(kannada)

# display movies whre actor is yash
yash=[lst[1] for lst in movies if lst[2]=="Yash"]
print(yash)


# which language most number of movies
lan_list=[m[3] for m in movies]
lan_count={ l:lan_list.count(l)for l in lan_list}
print("conut",lan_count)
lan_count_list=[[v,k] for k,v in lan_count.items()]
print(sorted(lan_count_list,reverse=True)[0])



# movie with max budget
max_bud=max([lst[5] for lst in movies])
max_movie=[lst[1] for lst in movies if lst[5]==max_bud]
print(max_movie)
# languages
lan={lst[3] for lst in movies}
print(lan)