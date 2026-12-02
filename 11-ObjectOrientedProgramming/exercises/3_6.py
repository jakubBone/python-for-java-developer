# A program that adjusts the TV volume in the range 0-10 and shows it in the TV status.

class TV:
    def __init__(self):
        self.is_on = False
        self.__channel_no = 1  # __ makes the attribute private: it is changed only through set_channel()
        self.__channels = []  # __ makes the list private: it is changed only through set_channels()
        self.__volume = 0  # __ makes the volume private: it is changed only through volume_up() and volume_down()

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

    # returns the current volume level (plain method, not a property)
    def get_volume(self):
        return self.__volume

    def volume_up(self):
        if self.__volume < 10:  # cannot go above 10
            self.__volume += 1

    def volume_down(self):
        if self.__volume > 0:  # cannot go below 0
            self.__volume -= 1

    def show_status(self):
        if not self.is_on:
            print("TV is off")
            return
        status = f"TV is on, channel {self.get_channel_no()}"
        if 1 <= self.get_channel_no() <= len(self.__channels):
            status += f" ({self.__channels[self.get_channel_no() - 1]})"
        status += f", volume {self.get_volume()}"
        print(status)

def main():
    television = TV()
    television.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "Canal+"])
    television.turn_on()
    television.show_status()
    for _ in range(12):      # trying to go above 10 (up to 11)
        television.volume_up()
    television.show_status()
    for _ in range(4):
        television.volume_down()
    television.show_status()
    for _ in range(15):      # trying to go below 0
        television.volume_down()
    television.show_status()
    television.turn_off()
    television.show_status()

if __name__ == "__main__":
    main()
