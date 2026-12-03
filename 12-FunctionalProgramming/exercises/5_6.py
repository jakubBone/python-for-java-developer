# A program that displays employees with the surname in capitals followed by the first name, using map() and a lambda function.

employees = [("Smith", "Lucy"), ("Jones", "Janet"), ("Lee", "Jerry"),
             ("Jackson", "Peter"), ("Johnson", "Rick"),
             ("Lewis", "Terry"), ("Clarke", "Robin")]

# tuple (surname, first name) -> "SURNAME, First"
formatted = map(lambda e: f"{e[0].upper()}, {e[1]}", employees)

for employee in formatted:
    print(employee)
