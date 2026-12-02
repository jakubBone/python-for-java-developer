# A program with a Statistics class that stores numbers and calculates their basic statistics.

class Statistics:
    def __init__(self):
        self.__numbers = []  # __ makes the list private: numbers are added only through add_number()

    # returns a copy of the list, so the original cannot be changed from outside
    # Other solution: a property (@property) would allow stats.numbers instead of stats.get_numbers()
    def get_numbers(self):
        return list(self.__numbers)

    def add_number(self, number):
        self.__numbers.append(number)

    def show_numbers(self):
        parts = []
        for n in self.__numbers:
            parts.append(str(n))  # str(n) number -> string
        # glue the texts together putting space between them (using join())
        print(" ".join(parts))    

    def maximum(self):
        return max(self.__numbers) # maximum number

    def minimum(self):
        return min(self.__numbers) # minimum number

    def mean(self):
        return sum(self.__numbers) / len(self.__numbers)

    def median(self):
        ordered = sorted(self.__numbers)  # sorted() returns a new list, the original stays unchanged
        middle = len(ordered) // 2        # // is integer division (no rest): 5 // 2 = 2, the index of the middle element
        if len(ordered) % 2 == 1:         # odd numbers count (PL nieparzyste): the middle element
            return ordered[middle]
        return (ordered[middle - 1] + ordered[middle]) / 2  # even numbers count: average of two middle elements

    def print_summary(self):
        print(f"Minimum: {self.minimum()}")
        print(f"Maximum: {self.maximum()}")
        print(f"Arithmetic mean: {self.mean():.2f}")
        print(f"Median: {self.median()}")

def main():
    stats = Statistics()
    count = int(input("How many numbers? "))
    for _ in range(count):
        stats.add_number(float(input("Enter a number: ")))
    stats.show_numbers()
    stats.print_summary()

if __name__ == "__main__":
    main()
