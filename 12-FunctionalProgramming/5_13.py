# A program that creates a bar chart of the total number of medals won by each country, using map() to prepare the chart data.

# pyplot module from matplotlib library 
# as alias 'plt'
# easily create charts 
import matplotlib.pyplot as plt

medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}]
 

countries = list(map(lambda c: c["country"], medals))
totals = list(map(lambda c: c["gold"] + c["silver"] + c["bronze"], medals))

# Create a bar chart.
# 'cities' list - horizontal axis (X)
# 'values' list - bar heights on the vertical axis (Y).
plt.bar(countries, totals)

plt.title("Total medals won by country")
plt.xlabel("Country")
plt.ylabel("Number of medals")
plt.show()
