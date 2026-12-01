from idlelib import replace


def numbers_average(num):
    print(f"analyze for {num}")
    if num.isnumeric():
        num_as_int = int(num)

        print(f"num_as_int: {num_as_int}")
        return num_as_int

    elif "-" in num:
        num = num.replace("-", "")
        num_as_int = int(num)
        return num_as_int
    else:
        num_as_float = float(num)
        num_as_float = round(num_as_float)
        return num_as_float

num1="123"
num2="-44"
num3="1.5"

num1_new = numbers_average(num1)
num2_new = numbers_average(num2)
num3_new = numbers_average(num3)
avg = (num1_new + num2_new + num3_new)/3
print(f"the average is {avg} , of {num1_new} , {num2_new} , {num3_new}")

