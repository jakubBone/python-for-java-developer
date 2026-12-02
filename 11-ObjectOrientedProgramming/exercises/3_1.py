# A program that creates a TV set and shows whether it is on or off.

class TV:
    def __init__(self):
        self.is_on = False  # the TV starts turned off

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def show_status(self):
        if self.is_on:
            print("TV is on")
        else:
            print("TV is off")

def main():
    # object creation
    television = TV()

    # object usage
    television.show_status()
    television.turn_on()
    television.show_status()
    television.turn_off()
    television.show_status()

if __name__ == "__main__":
    main()
