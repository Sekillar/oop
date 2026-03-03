class Rectangle:
    def __init__(self, length: int = 1, width: int = 1):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

rect = Rectangle()
rect_2 = Rectangle(2, 8)
print(rect.area())
print(rect_2.area())