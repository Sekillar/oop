# """
# Управление приватными данными
# """
#
# class BankAccount:
#     BANK_NAME = "Easy Bank"
#     MIN_BALANCE = 0
#
#     def __init__(self, owner, balance):
#         self.__owner = owner
#         self.__balance = balance
#
#     """
#     так как атрибуты приватные, то смотреть их напрямую невозможно,
#     нужна функция
#     """
#     def get_balance(self):
#         return self.__balance
#
#     def set_balance(self, value):
#         self.__balance = value
#
# a1 = BankAccount("Olga", 1000)

"""
Не всегда удобно пользоваться формой записи ниже, тк мы можем
хотеть пользоваться как атрибутом, а не как методом, что бы
это ни значило... property!
"""
# print(a1.get_balance())
# a1.set_balance(200)
# print(a1.get_balance())

class BankAccount:
    BANK_NAME = "Easy Bank"
    MIN_BALANCE = 0

    def __init__(self, owner, balance):
        self.__owner = owner
        self.__balance = balance

    """разрешает изменять приватные атрибуты напрямую через
    эзепляр класса
    создает из функции декоратор
    """
    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < self.MIN_BALANCE:
            raise ValueError(f"Баланс не может быть меньше, чем {self.MIN_BALANCE}")
        self.__balance = value

    """
    Итого есть геттер и сеттер для приватных
    """

a1 = BankAccount("Olga", 1000)
print(a1.balance)
a1.balance = 111
print(a1.balance)
