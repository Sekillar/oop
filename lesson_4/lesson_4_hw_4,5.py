class Employee:
    def __init__(self, name, salary):
        self.__name = name
        self.__salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value: int):
        if value <= 0:
            raise ValueError("Зарплата должна быть положительным числом")
        self.__salary = value

    @salary.deleter
    def salary(self):
        print("Зарплата удалена")
        del self.__salary

e = Employee("Daniil", 5000)
print(e.salary)   # 5000
e.salary = 8000
print(e.salary)   # 8000
# e.salary = -100   # ❌ ValueError
del e.salary
print(e.__dict__)