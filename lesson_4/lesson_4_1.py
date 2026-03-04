from datetime import datetime

class BankAccount:
    BANK_NAME = "Easy Bank" # class attribute
    MIN_BALANCE = 0 # class attribute

    def __init__(self, owner, balance):
        self.owner = owner # sample attribute
        self.balance = balance # sample attribute

    @classmethod
    def set_min_balance(cls, value):
        cls.MIN_BALANCE = value

    """
    метод, который вызывается при обращении к любому элементу в классе
    чтобы он правильно работал прописываем все то же самое, что и используется
    в глобальном элемете
    """
    def __getattribute__(self, name):
        print(f"[LOG] "
              f"{datetime.now().strftime("%Y.%m.%d %H:%M:%S ")}"
              f"Доступ к атрибуту {name}")
        return object.__getattribute__(self, name)

    """"
    При каждом присвоении вызывается, можно дописать логику проверки
    валидности присваиваемых данных
    """
    def __setattr__(self, key, value):
        if key == 'balance' and value < self.MIN_BALANCE:
            raise ValueError(f"Баланс не может быть меньше, чем {self.MIN_BALANCE}")
        print(f"[LOG] "
              f"{datetime.now().strftime("%Y.%m.%d %H:%M:%S ")}"
              f"Изменение атрибута {key} на значение {value}")
        return object.__setattr__(self, key, value)

    """
    вызывается когда нет такого атрибута у класса, можно что-то по умолчанию
    поставить заглушку
    """
    def __getattr__(self, name):
        print(f"[WARN] "
              f"{datetime.now().strftime("%Y.%m.%d %H:%M:%S ")}"
              f"Атрибут {name} не найден")
        return None

    """
    вызывается когда удаляем какой-то тарибут 
    """
    def __delattr__(self, name):
        print(f"[LOG] "
              f"{datetime.now().strftime("%Y.%m.%d %H:%M:%S ")}"
              f"Удален атрибут {name}")
        return object.__delattr__(self, name)


a1 = BankAccount("Olga", 10_000)
a1.credit
# a2 = BankAccount("Bob", 100)
#
# a2.balance = 100
# a1.balance = 1_000_000

# Ошибка происходит, когда в экземпляре пытаются менять атрибут класса
# Меняется ТОЛЬКО у экземпляра, не у всего класса
# Избегаем - через метод класса set_min_balance
#a1.MIN_BALANCE = -100
# a1.set_min_balance(-100)
#
# print(a1.MIN_BALANCE)
# print(a2.MIN_BALANCE)
#
# print(a1.balance)
# print(a2.balance)
#
# print(a1.__dict__)
# print(a2.__dict__)
