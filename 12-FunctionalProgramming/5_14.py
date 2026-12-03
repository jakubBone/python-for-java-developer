# A program that calculates the percentage of incorrectly filled 500 ml bottles (2% tolerance), using filter() and a higher order function.

filled = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]
capacity = 500
tolerance = 2  # percent

# higher order function: returns a function that checks if a bottle is outside the tolerance
def is_incorrect(cap, tol):
    # Takes a single bottle ('ml'), e.g. passed from a list by filter()
    # returns True if it is outside the tolerance
    return lambda ml: abs(ml - cap) > cap * tol / 100

incorrect = list(filter(is_incorrect(capacity, tolerance), filled))
percent = len(incorrect) / len(filled) * 100

print(f"Bottle capacity:    {capacity}ml")
print(f"Filling tolerance:  {tolerance}%")
print("Filled bottles:     " + ",".join(map(str, filled)))
print(f"Incorrectly filled: {percent:.0f}%")
