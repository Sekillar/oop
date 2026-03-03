import math
from time import clock_settime


class Circle:
    MIN_RADIUS = 1
    MAX_RADIUS = 1_000

    def __init__(self, radius):
        if not self.is_valid_radius(radius):
            raise ValueError(
                f"Radius must be ..."
            )
        self.radius = radius

    def print_info(self):
        print(f"Radius: {self.radius}\n"
              f"Допустимый диапазон: {self.MIN_RADIUS}, {self.MAX_RADIUS}\n"
              )

    @classmethod
    def is_valid_radius(cls, r:int) -> bool:
        return cls.MIN_RADIUS <= r <= cls.MAX_RADIUS

    @staticmethod
    def area(radius):
        return math.pi * radius ** 2

print(Circle.is_valid_radius(500))
print(Circle.is_valid_radius(1500))

c = Circle(10)
print(c.area(c.radius))
c.print_info()