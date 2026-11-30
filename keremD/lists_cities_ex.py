cities = ["Lod","Haifa","Jerusalem","London","Rome"]
max = 0
max_city= ""
for city in cities:
    if len(city)>max:
        max=len(city)
        max_city=city
    elif len(city)== max:
        max_city=city
    else:
        continue
print(max_city)

