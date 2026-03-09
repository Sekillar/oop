import math
from encodings.punycode import selective_find


class Shape:
    def area(self):
        return 0

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Square(Shape):
    def __init__(self, width):
        self.width = width

    def area(self):
        return self.width * self.width

c = Circle(5)
s = Square(4)

print(c.area())  # ~78.5
print(s.area())  # 16
