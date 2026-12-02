# A program that models a smartphone with its states (attributes) and behaviors (methods).

class Smartphone:
    def __init__(self, model):
        # states
        self.model = model
        self.is_on = False
        self.battery = 100   # battery level in %
        self.volume = 5      # volume level 0-10

    # behaviors (verbs in method names)
    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def make_call(self, number):
        if self.is_on:
            self.battery -= 2  # a call uses some battery
            print(f"Calling {number}...")
        else:
            print("The phone is off")

    def charge(self):
        self.battery = 100

    def show_info(self):
        status = "on" if self.is_on else "off"
        print(f"{self.model}: {status}, battery {self.battery}%, volume {self.volume}")

phone = Smartphone("Galaxy")
phone.show_info()
phone.turn_on()
phone.make_call("555 234 000")
phone.show_info()
phone.charge()
phone.turn_off()
phone.show_info()
