# A program that shows the TV status together with the channel number, which is printed only when the TV is on.

class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1  # the TV starts on channel 1

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def show_status(self):
        if self.is_on:
            print(f"TV is on, channel {self.channel_no}")
        else:
            print("TV is off")

def main():
    television = TV()
    television.show_status()
    television.turn_on()
    television.show_status()
    television.turn_off()
    television.show_status()

if __name__ == "__main__":
    main()
