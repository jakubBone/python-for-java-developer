# A program with a Stadium class that stores the number of fans in each sector and counts fans in chosen sectors.

class Stadium:
    def __init__(self, sectors):
        self.sectors = sectors  # dictionary: sector letter -> number of fans

    def m1(self, s, n):
        # changes the number of fans in sector s, or adds a new sector s
        self.sectors[s] = n

    def m2(self, s):
        # sum of fans in the sectors listed in the text s; unknown sectors count as 0
        total = 0
        for letter in s:
            total += self.sectors.get(letter, 0)  # 0 for a sector that does not exist
        return total

stadium = Stadium({"A": 120, "D": 150, "G": 90, "K": 110})
stadium.m1("G", 130)
print(stadium.m2("GD"))  # 280
print(stadium.m2("KEJ"))  # 110
