# A program that displays the students whose test results are between 50 and 70 points, using filter() and a lambda function.

test_results = [
    {"name": "Peter", "result": 27},
    {"name": "Anna", "result": 63},
    {"name": "Robert", "result": 92},
    {"name": "Paul", "result": 46},
    {"name": "Barbara", "result": 52}]

# keeps the students whose result is in the range 50-70 (both included)
selected = filter(lambda s: 50 <= s["result"] <= 70, test_results)

for student in selected:
    print(f"{student['name']}: {student['result']}")
