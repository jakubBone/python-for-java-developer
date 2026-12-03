# A program that converts speed from meters per second to kilometers per hour, using a lambda function.

# anonymous function that converts m/s to km/h
ms_to_kmh = lambda ms: ms * 3.6

print(f"10 m/s = {ms_to_kmh(10):.0f} km/h")
print(f"35 m/s = {ms_to_kmh(35):.0f} km/h")
