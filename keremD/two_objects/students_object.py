class Student :
    def __init__(self, age, name):
        self.name = name
        self.age = age
        print(f"name is {name} , age is {age}")


    def avg_grade(self, grades):
         if not grades:
             return 0
         total_sum = sum(grades)
         avg = total_sum / len(grades)
         print(f"The average is {avg}")
         return avg

    def 