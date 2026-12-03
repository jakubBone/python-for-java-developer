# A program that calculates the average speed of a vehicle from distance and travel time, using a function.

# average speed = distance / time in hours (minutes are converted to hours)
def avg_speed(distance, hours, minutes):
    return distance / (hours + minutes / 60)

distance = float(input("Enter distance in km: "))
hours = int(input("Enter number of travel hours: "))
minutes = int(input("Enter number of travel minutes: "))

print(f"Average speed: {avg_speed(distance, hours, minutes):.1f} km/h")
