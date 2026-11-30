
price=("128$")
il_price= price.replace("$" , "ILS")
#הסימן הראשון הוא הסימן שאני רוצה להחליף והשני הוא זה שרוצה להחליף בו
print(il_price)


print("========================================================")


price2=("128$")
price_int = price2.replace("$" , "")
print(price_int)
#casting = המרה
price_int_2 = int(price_int)
NewPrice = price_int_2 - 8
print(NewPrice)

print("=======================================================")

text = "The price is 28ILS including tax"
index_start = text.index("is")+3 #חותכים מis
#בגלל שזה הדפיס לי עם IS אז אני צריכה להתחיל אחרי ה IS לכן אני עושה +3
index_end = text.index("ILS")
price_text = text[index_start:index_end]
Int_price = int(price_text)
Price2= Int_price + 2
print(Price2)

print("==================================================")

price_one = "28$"
price_two = "12$"
price_one_up = price_one.replace("$" , "")
price_two_up = price_two.replace("$" , "")
int_price_one = int(price_one_up)
int_price_two = int(price_two_up)
total_price = int_price_one + int_price_two
print(f"{total_price}$")

print("=======================================================")

