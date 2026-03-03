"""
attr - public
_attr - protected (only internal usage inside class and inheritants)
__attr - private (access only inside of the class)


"""

class BankAccount:
    MIN_BALANCE = 0
    MAX_BALANCE = 1_000_000

    def __init__(self, owner: str, balance:int):
        self._owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount: int):
        self.__balance += amount

    @classmethod
    def demo(cls):
        return cls(owner="Test", balance=10_000)

ba = BankAccount.demo()

"""
так делать нельзя:
print(ba._owner)
print(ba.balance)
"""
print(ba._BankAccount__balance)
print(ba.__dict__)