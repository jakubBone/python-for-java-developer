# A program that calculates the sum of even (PL parzyste) numbers, using filter(), reduce() and lambda functions.

from functools import reduce

numbers = [2, 4, 6, 3, 7, 5]

# filter() keeps the even numbers
even_numbers = filter(lambda x: x % 2 == 0, numbers)

# reduce() adds them up
result = reduce(lambda x, y: x + y, even_numbers)

print(f"Sum of even numbers: {result}")
