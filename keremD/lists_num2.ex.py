numbers = [5,7,9,0,12,10]
sum2 = 1
for num in numbers:
    if num == 0 :
        break
    sum2 *= num
print(f"the sum is {sum2}")