# A module with the Thermometer class: it measures a random temperature from 34.0 to 42.0 C.

import random

class Thermometer:
    def __init__(self):
        self.is_on = False
        self.temperature = None  # no measurement yet

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def measure(self):
        if self.is_on:
            # random number in the range 34.0-42.0, rounded to 0.1 degree
            self.temperature = round(random.uniform(34.0, 42.0), 1)

    def display(self):
        if self.temperature is None:
            print("No measurement yet")
            return
        message = f"Temperature: {self.temperature}C"
        if self.temperature >= 37:
            message += " (fever)"
        print(message)
        if self.temperature >= 41.0:
            print("CRITICAL TEMPERATURE!!")
