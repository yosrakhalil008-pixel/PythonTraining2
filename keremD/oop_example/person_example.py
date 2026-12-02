class   Person:
    def __init__(self, is_female, age , name ):
        self.name = name
        self.age = age
        self.is_female = is_female

    def get_tax_data(self,salary):
        tax = salary * 0.18
        print(f"Your tax data is: {tax}$")
        return tax
    def get_private_name(self , name ):
        names = name.split(" ")
        private_name = names[0]
        print(f"the name is : {private_name}")
        return private_name
    def age_higher_than_25(self,name ,age):
        if age >= 25:
            print(f"{name} age is higher than 25 : {age} years old")
            return True
        else:
            print(f"{name} age is lower than 25 : {age} years old")
            return False
