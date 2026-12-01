example = "the price is 28$ including tax"

#splits the sentence to a 6 items list
example_split = example.split(" ")

#splits the item on index 3 only
price_by_split = example_split[3]

print(example_split , price_by_split)
