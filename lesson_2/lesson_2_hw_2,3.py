class Point:
    def set_coords(self, x: int, y:int):
        self.x = x
        self.y = y

    def get_coords(self):
        return self.x, self.y

p = Point()
p.set_coords(7, 12)
print(p.get_coords())
p.set_coords(-3, 5)
print(p.get_coords())

print(getattr(p, 'get_coords')())