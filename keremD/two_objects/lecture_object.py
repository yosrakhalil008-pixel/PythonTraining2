class Lecturer:
    def __init__(self , name , subject):
        self.name = name
        self.subject = subject

    def average_stud_grade(self , grade_1 , grade_2):
        average_stud = (grade_1 + grade_2)/2
        print(f"The average grade for two students is {average_stud}")
        return average_stud

    def average_calc_by_list(self , student_list):
        many_students = sum(student_list)/len(student_list)
        print(f"The average grade for all the students is {many_students}")
        return many_students