# A program that calculates the area and the perimeter of two squares.

class Square:
    def __init__(self, a):
        self.a = a  # side length

    def area(self):
        return self.a * self.a

    def perimeter(self):
        return 4 * self.a  # a square has four equal sides

square1 = Square(4)
square2 = Square(6)

print('Square with side 4:')
print(f'Area is {square1.area()}, Perimeter is {square1.perimeter()}')
print('Square with side 6:')
print(f'Area is {square2.area()}, Perimeter is {square2.perimeter()}')
