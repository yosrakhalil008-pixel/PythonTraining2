from keremD.two_objects.students_object import Student

noa_student = Student( 24,"Noa")
or_student = Student("Or" ,20)


grade_noas = [99,55,88,100,65]
grade_noa = noa_student.avg_grade(grade_noas)
grade_ors = [99,55,88,100,65]
grade_or = or_student.avg_grade(grade_ors)



print(grade_noa)
print(grade_or)

