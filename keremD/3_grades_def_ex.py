def grade_calculator(grade):
    if grade <= 55:
        print(f"your {grade} is failed")
        new_grade = grade


    elif 55 < grade <= 90:
        new_grade = grade + 10
        print(f"your {grade} is passed (with +10 bonus: {new_grade})")

    else:
        print(f"your {grade} is excellent")
        new_grade = grade + 10

    return new_grade

new_grades =[]
grades = [54 , 87 ,98]
for grade in grades:
    new_grade =grade_calculator(grade)
    new_grades.append(new_grade)
print(new_grades)

def average(num):
    sum = 0
    total = 0
    for num in new_grades:
        sum += num
        total += 1
    average = sum/total
    return new_grades , average
average = average(new_grades)
print(f"the new grades is {new_grades} , the average is {average}")

