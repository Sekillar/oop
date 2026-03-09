"""
object - основной класс, от которого наследуются все остальные
"""
from pickletools import string1


class BasePage(object):
    pass

class LoginPage(BasePage):
    pass

"""
LoginPage -> BasePage -> object
"""
# print(issubclass(LoginPage, BasePage))
# print(issubclass(BasePage, LoginPage))

"""
Проверяем является ли объект производным класса
"""
lp = LoginPage()
# print(isinstance(lp, LoginPage))

"""
Object - главный класс, от которого наследуюется вообще все
"""
# print(issubclass(int, object))
# print(issubclass(list, object))
# print(issubclass(str, object))

class Str(str):
    def __str__(self):
        return "Это строка " + self

s1 = str("ndsjkfndis")
print(s1)
s2 = Str("gnrjgwrn")
print(s2)

