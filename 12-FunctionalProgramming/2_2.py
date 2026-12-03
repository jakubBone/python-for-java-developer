# A program that sorts names by their length, using sorted() and a lambda function.

names = ["James", "Emily", "William", "Olivia", "Benjamin", "Sophia", "Henry"]

# key= tells sorted() what to compare: the length of each name
by_length = sorted(names, key=lambda name: len(name))

for name in by_length:
    print(name)
