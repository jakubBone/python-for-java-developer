# A program that calculates the third power of the numbers from 1 to 20, using map() and a lambda function.


numbers = list(range(1, 21))

# map() applies the lambda to every number
cubes = list(map(lambda x: x ** 3, numbers))

print(cubes)
