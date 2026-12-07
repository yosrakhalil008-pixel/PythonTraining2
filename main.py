import datetime
while True:
    answer=input("add student (y/n):")
    if answer.upper()=="N":       #פונקציה שעושה המרה מסמול לקאפיתל
        print("goodbye..")
        time.sleep(3)            #פונקציה שמחכה כמה שניות
        break
    elif answer.upper()=="Y":
           id=input("enter student id:")
           fname=input("enter student name:")
           lname=input("enter student last name:")
           phone=input("enter student phone number:")
           city=input("enter student city:")
           birthday=input("enter student birthday:")

           now=datetime.datetime.now()
           date=datetime.date("%d/%m/%Y %H:%M:%S")

           student=(id+":"+fname+":"+lname+":"+ phone+":" +city+ ":"+birthday )
           print(student)
