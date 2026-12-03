# A program that displays the speeds higher than the permitted 50 km/h, using filter() and a lambda function.

speeds = [48, 47, 54, 50, 42, 68, 39, 46]

# keeps only the speeds greater than 50
too_fast = list(filter(lambda speed: speed > 50, speeds))

# str - converts each element to a string 
# joins them with commas and prints the full list
print("Recorded values: " + ",".join(map(str, speeds)))
print("Speed too high: " + ",".join(map(str, too_fast)))
