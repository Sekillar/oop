class Person:
    def __init__(self, name:str, age:int):
        self.name = name
        self.age = age

    def show_info(self):
        return f"Имя: {self.name}, возраст: {self.age}"

    def __del__(self):
        print(f"Удален объект: {self.name}")

o = Person("olga", 29)
print(o.show_info())
o.__del__()
