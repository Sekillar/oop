class Animal:
    color: "green"
    instance = None

    def __new__(cls, *args, **kwargs):
        print("Вывоз __new__")
        if cls.instance is None:
            cls.instance = super().__new__(cls)
        return cls.instance

    def __init__(self, paws: int = 4):
        print("Вывоз __init__")
        self.paws = paws

animal = Animal()
animal_2 = Animal()

print(id(animal))
print(id(animal_2))