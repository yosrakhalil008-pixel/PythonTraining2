from keremD.oop_example.person_example import Person

noa_singer = Person(True,24,"Noa Kirel")
daniel_not_singer=  Person(False,27,"Daniel Perez")

#function play on noa
dan_tax =daniel_not_singer.get_tax_data(40000)
noa_tax =noa_singer.get_tax_data(15000)
daniel_not_singer.get_private_name("Daniel Perez")

if noa_tax > dan_tax:
    print(f"Noa has the highest tax rate and it is: {noa_tax}")
elif noa_tax < dan_tax:
    print(f"Daniel has the highest tax rate and it is: {dan_tax}")
else:
    print(f"Daniel and Noa have the same tax rate and it is: {noa_tax}")

noa_singer.age_higher_than_25("Noa",24)
daniel_not_singer.age_higher_than_25("Daniel",28)


print(f"end of test")