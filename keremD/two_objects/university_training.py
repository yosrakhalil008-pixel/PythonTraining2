from keremD.two_objects.lecture_object import Lecturer
from keremD.two_objects.students_object import Student

noa_student = Student("noa" , 18)
mia_student = Student("mia" , 19)
sulaf_student = Student("Sulaf" , 18)


kobi_lecturer = Lecturer("Kobi" , "Python")


noa_grade = noa_student.average_grade("noa" , [100 , 92 , 95 , 89])
mia_grade = mia_student.average_grade("mia" , [90 , 75 , 56 , 67])
sulaf_grade = sulaf_student.average_grade("sulaf" , [80 , 94 , 100 , 88])
kobi_lecturer.average_stud_grade(grade_1=noa_grade, grade_2=mia_grade)


kobi_lecturer.average_calc_by_list(student_list=[noa_grade, mia_grade , sulaf_grade])
