def dates_list_ex(date):
    if "-01-" in date:
        return 1
    else:
        return 0

dates = ["01-01-2023", "02-01-2023", "03-12-2023", "25-01-2023", "03-02-2023", "22-01-2023"]

total = 0

for date in dates :
    total += dates_list_ex(date)

print(f"total payment price is {total} dollars.")