# A program that shows the TV status with the channel name, but only when the channel number exists in the list.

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
        if not self.is_on:
            print("TV is off")
            return
        status = f"TV is on, channel {self.get_channel_no()}"
        # the channel name exists only if the number is on the list (list index = number - 1)
        if 1 <= self.get_channel_no() <= len(self.__channels):
            status += f" ({self.__channels[self.get_channel_no() - 1]})"
        print(status)

def main():
    television = TV()
    television.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "Canal+"])
    television.turn_on()
    television.show_status()
    for number in [4, 1, 7, 9, 2]:
        television.set_channel(number)
        television.show_status()
    television.turn_off()
    television.show_status()

if __name__ == "__main__":
    main()
