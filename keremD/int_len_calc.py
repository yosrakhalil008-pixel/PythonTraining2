
number=input("enter number")
if number.count("-")>0 :
    print("Negative number found")
    number = number.replace("-", "")
    len_number = len(number)
else:
    num_as_str = str(number)
    len_number = len(num_as_str)

#עכשיו נעשה קוד על איך נתנהג כשיש נקודה בקלט

if "." in number :
    index = number.index(".")
    number = number[:index]
    len_number = len(number)
    print(f"break point")
else:
    number_as_str = str(number)
    len_number = len(number_as_str)


#עכשיו אם המספר הראשון הוא 0

    index = number.index("0")
    if index == 0 :
        number = number[index+1:]
        len_number = len(number)
    else:
        index = number.index("0")
        len_number = len(number)
print(f"the length is {len_number} ")