# A program that creates two songs and prints their data in the given format.

class Song:
    def __init__(self, artist, title, album, year):
        self.artist = artist
        self.title = title
        self.album = album
        self.year = year

    def __str__(self):
        # print() calls this method and prints the returned string
        # Without __str__, print(song1) gives: type and memory address: <__main__.Song object at 0x...> 
        # type(song1) -> <class '__main__.Song'>
        return (
            f"Performer: {self.artist}\n"
            f"Title:     {self.title}\n"
            f"Album:     {self.album}\n"
            f"Year:      {self.year}"
        )

song1 = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)
song2 = Song("Queen", "Bohemian Rhapsody", "A Night at the Opera", 1975)

print(song1)
print()
print(song2)
