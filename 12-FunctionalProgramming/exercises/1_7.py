# A program that checks with a lambda function whether a number entered from the keyboard is even.

# anonymous function: True if the number is even
is_even = lambda number: number % 2 == 0

number = int(input("Enter a number: "))
print(f"{number} is even: {is_even(number)}")
