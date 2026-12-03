# A program that converts credit card payments from euro to zlotys (1 EUR = 4.5 PLN), using map() and a lambda function.

transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]

# map() applies the lambda to every element; list() turns the result into a list
transactions_in_pln = list(map(lambda x: round(x * 4.5, 2), transactions_in_eur))

for amount in transactions_in_pln:
    print(amount)
