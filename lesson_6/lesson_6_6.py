class Widget:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Button(Widget):
    def __init__(self, x, y, label):
        super().__init__(x, y)
        self.label = label

btn = Button(100, 200, "OK")
print(btn.x, btn.y, btn.label)