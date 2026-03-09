class Sumator:
    def __init__(self):
        self.count = 0

    def __call__(self, my_int):
        self.count = self.count + my_int
        return self.count

s = Sumator()
print(s(5))
print(s(10))
print(s(-2))