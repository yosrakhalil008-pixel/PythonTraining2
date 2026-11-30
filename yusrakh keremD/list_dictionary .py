cities = ["London" , "Paris" , "Rome" , "Lod","New-York", "Haifa" ]
nums= [23,45,33,55,0,99,56]
for city in cities:
    if "-" in city:
        break
    length = len(city)
    print(f"in {city} city there are {length} letters.")

