# A program that calculates the fares (PL "opłaty" )of two taxi rides and prints a receipt for each of them.

class TaxiRide:
    def __init__(self, rate_per_km):
        self.rate_per_km = rate_per_km  # value in EUR (e.g. EUR2)
        self.distance = 0
        self.fare = 0

    def calculate_fare(self, distance):
        self.distance = distance
        self.fare = self.distance * self.rate_per_km

    def print_receipt(self):
        print("TAXI RECEIPT")
        print(f"Distance: {self.distance} km")
        print(f"Rate: EUR {self.rate_per_km} per km")
        print(f"Fare: EUR {self.fare}")

def main():
    # two different ride objects
    ride1 = TaxiRide(2)
    ride1.calculate_fare(12)
    ride1.print_receipt()

    print()

    ride2 = TaxiRide(2.5)
    ride2.calculate_fare(7.5)
    ride2.print_receipt()

if __name__ == "__main__":
    main()
