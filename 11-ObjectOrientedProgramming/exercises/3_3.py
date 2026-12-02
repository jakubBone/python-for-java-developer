# A program that changes the channel of a TV set with a set_channel() method.

class TV:
    def __init__(self):
        self.is_on = False
        self.__channel_no = 1  # __ makes the attribute private: it is changed only through set_channel()

    # returns the current channel number (plain method, not a property)
    # Other solution: a property (@property) would allow to use tv.channel_no instead of tv.get_channel_no()
    def get_channel_no(self):
        return self.__channel_no

    # set_channel() changes the channel
    # Other solution: a setter (@channel_no.setter) would allow to user tv.channel_no = 5 instead tv.set_chanel
    # (the setter requires a @property getter with the same name first)
    def set_channel(self, new_channel_no):
        self.__channel_no = new_channel_no

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def show_status(self):
        if self.is_on:
            print(f"TV is on, channel {self.get_channel_no()}")
        else:
            print("TV is off")

def main():
    television = TV()
    television.show_status()
    television.turn_on()
    television.show_status()
    television.set_channel(5)
    television.show_status()
    television.turn_off()
    television.show_status()

if __name__ == "__main__":
    main()
