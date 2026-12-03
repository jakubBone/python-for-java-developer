# A program that displays the employees whose surnames start with the letter J, using filter() and a lambda function.

employees = ["SMITH Lucy", "JONES Janet", "LEE Jerry",
             "JACKSON Peter", "JOHNSON Rick",
             "LEWIS Terry", "CLARKE Robin"]

# filter() keeps only the names for which the lambda returns True
emp_j = list(filter(lambda e: e.startswith("J"), employees))

for employee in emp_j:
    print(employee)
