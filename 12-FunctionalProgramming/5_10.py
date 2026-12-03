# A program that creates a bar (słupkowy PL) chart of the temperatures measured in the cities, using map() to prepare the chart data.

# pyplot module from matplotlib library 
# as alias 'plt'
# easily create charts 
import matplotlib.pyplot as plt

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

# map() creates two lists: city names and their temperatures
cities = list(temperatures.keys())
values = list(map(lambda town: temperatures[town], temperatures))

# Create a bar chart.
# 'cities' list - horizontal axis (X)
# 'values' list - bar heights on the vertical axis (Y).
plt.bar(cities, values)

# main title at the top of the chart
plt.title("Temperatures in cities")
plt.xlabel("City")
plt.ylabel("Temperature (*C)")
plt.show()
