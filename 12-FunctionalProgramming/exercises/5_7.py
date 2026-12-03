# A program that calculates the ski jumping total points: the highest and lowest judge scores are discarded.

# each tuple holds the five judges' scores for one competitor
ratings = [(17, 15, 16, 17, 15),
           (16, 18, 19, 17, 19),
           (19, 15, 15, 19, 18),
           (18, 17, 19, 15, 16)]

# for each competitor: sum of all scores minus the lowest and the highest one
totals = list(map(lambda r: sum(r) - min(r) - max(r), ratings))

print(totals)
