# A program that displays the numbers from 1 to 20 divisible by both 2 and 3, using filter() and a lambda function.

numbers = list(range(1, 21))

# keeps only the numbers with no remainder after division by 2 and by 3
divisible = list(filter(lambda x: x % 2 == 0 and x % 3 == 0, numbers))

print(divisible)
