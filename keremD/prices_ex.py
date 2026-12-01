def prices_ex(price):
    if "$" in price:
       price = price.replace("$","")
    elif "ILS" in price:
       price = price.replace("ILS","")
    int_price = int(price)
    new_price = int_price + 5
    new_price_list.append(new_price)
    return new_price


price_1 = "28$"
price_2 = "30$"
price_3 = "40ILS"

new_price_list = []

new_price_1 = prices_ex(price_1)
new_price_2 = prices_ex(price_2)
new_price_3 = prices_ex(price_3)

print(new_price_list)