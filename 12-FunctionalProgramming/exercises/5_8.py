# A program that displays the test results that reach the minimum points to pass, using filter() and a higher order function.

test_results = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]

# higher order function: returns a function that checks the given limit
def min_pts(limit):
    return lambda pts: pts >= limit

print(f"Min 70 pts: {list(filter(min_pts(70), test_results))}")
print(f"Min 40 pts: {list(filter(min_pts(40), test_results))}")
print(f"Min 30 pts: {list(filter(min_pts(30), test_results))}")
