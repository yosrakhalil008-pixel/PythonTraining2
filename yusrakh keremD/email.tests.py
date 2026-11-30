email = input("Enter your email : ")
if "@" and "." in email:
    index = email.index("@")
    index2 = email.index(".")
    if index < index2:
        print("the email exists")
    else :
        print("the email does not exist")
else :
    print("the email does not exist")
