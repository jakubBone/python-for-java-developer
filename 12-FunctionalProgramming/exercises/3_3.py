# A program that calculates the total value of products in stock, using map(), sum() and a lambda function.

# (number of units, unit price)
stock = [(20, 5.50), (15, 8.30), (37, 3.85), (4, 11.60)]

print(f"Products in stock: {stock}")

# map() multiplies units by price for each product; sum() adds the values together
total_value = sum(map(lambda item: item[0] * item[1], stock))
print(f"Total value: {total_value:.2f}")
