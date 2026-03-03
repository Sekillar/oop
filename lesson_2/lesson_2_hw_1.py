class Person:
    def set_data(self, name: str, age: int):
        self.name = name
        self.age = age

    def get_data(self):
        return f"Имя: {self.name}, возраст: {self.age}"

person_one = Person()
person_one.set_data("Ольга", 29)
print(person_one.get_data())

person_two = Person()
person_two.set_data("Максюша", 37)
print(person_two.get_data())

