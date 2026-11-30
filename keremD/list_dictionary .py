from operator import index

cities = ["London" , "Paris" , "Rome" , "Lod","New-York", "Haifa" ]
nums= [23,45,33,55,0,99,56]
for city in cities:
    if "-" in city:
        continue
    else:
        length = len(city)
        print(f"in {city} city there are {length} letters.")

# מוציא לי את מה שיש במקום 1 שזה PARIS
city_second = cities[1]

# מכין רשימה חדשה עם PARIS ן LOD
new_city = cities[1:3]
before_last=cities[-2]
l = len(cities)


cities.insert(4,"Tel-Aviv")

cities.count("Tel-Aviv")

cities.remove("Tel-Aviv")


dic_example = {
    "first_name":"yus",      # key , value
    "last_name":"khalil",
    "age":18
}

age = dic_example.get("age")

#לך לדיקשנרי תמצא את age1 אם לא מצאת אז תוציא לי 20 באופין מיידי
age_1=dic_example.get("age2" , 20)

#עוד דרך לפנות לדיקשנרי להוציא ערך
age_2=dic_example["age"]

#מוציא לי אורך הדיקשנרי "מספר שורות"
l_dic= len(dic_example)




