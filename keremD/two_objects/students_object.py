class Student:
    def __init__(self, name , age):
        self.name = name
        self.age = age

    def average_grade(self , name , grades):
        average = sum(grades) / len(grades)
        print(f"The average grade for {name} is {average}")
        return average