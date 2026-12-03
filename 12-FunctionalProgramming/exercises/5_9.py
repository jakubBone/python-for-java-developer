# A program that displays the names of the towns with positive temperatures, using filter() and a lambda function.

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

# filter() over the town names: keep the town if its temperature is above 0
positive = list(filter(lambda town: temperatures[town] > 0, temperatures))

print("Cities with positive temperatures: " + " ".join(positive))
