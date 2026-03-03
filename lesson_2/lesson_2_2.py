"""
Dander методы
магические методы

методы с двуя двойныи подчеркиваниями от названия
"""

class Animal:
    color: "green"

    def __init__(self, paws: int = 4):
        print("Вывоз __init__")
        self.paws = paws

    def __del__(self):
        print("Удаление экземпляра класса:", self)

animal = Animal(6)
print("Завершение программы")
del animal
# print(animal.__dict__)
