# A program that stores the list of TV channels and displays it.

class TV:
    def __init__(self):
        self.is_on = False
        self.__channel_no = 1  # __ makes the attribute private: it is changed only through set_channel()
        self.__channels = []  # __ makes the list private: it is changed only through set_channels()

    # returns the current channel number (plain method, not a property)
    # Other solution: a property (@property) would allow tv.channel_no instead of tv.get_channel_no()
    def get_channel_no(self):
        return self.__channel_no

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    # set_channel() changes the channel
    # Other solution: a setter (@channel_no.setter) would allow tv.channel_no = 5 instead of tv.set_channel(5)
    # (the setter requires a @property getter with the same name first)
    def set_channel(self, new_channel_no):
        self.__channel_no = new_channel_no

    # returns a copy of the channel list, so the original cannot be changed from outside
    def get_channels(self):
        return list(self.__channels)

    def set_channels(self, channels_list):
        self.__channels = channels_list

    def show_channels(self):
        print("Channel list:")
        # enumerate(..., start=1) numbers the channels from 1
        for number, name in enumerate(self.__channels, start=1):
            print(f"{number}. {name}")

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
    television.show_channels()
    television.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"])
    television.show_channels()
    television.show_status()
    television.turn_off()

if __name__ == "__main__":
    main()
