def names_split(name_1 , name_2):
     name_1_split = name_1.split(" ")
     last_name_1 = name_1_split[-1]
     name_2_split = name_2.split(" ")
     last_name_2 = name_2_split[-1]

     if last_name_1 == last_name_2:
          print(f"{last_name_1} and {last_name_2} are same")
     else:
          print(f"{last_name_1} and {last_name_2} are different")
     return last_name_1, last_name_2

name_1="Noa Perez"
name_2="Daniel Perez"

last_name_1=names_split(name_1,name_2)
last_name_2=names_split(name_2,name_1)



