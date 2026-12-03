# A program that calculates the arithmetic mean of the grades without the 2.0 grades, using filter() and a lambda function.

grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

# filter() removes the 2.0 grades; the rest is averaged
passing_grades = list(filter(lambda grade: grade != 2.0, grades))
mean = sum(passing_grades) / len(passing_grades)

print(f"Arithmetic mean for grades <> 2.0 is {mean:.2f}")
