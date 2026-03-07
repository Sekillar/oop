class UserData:
    def __init__(self, email, age, is_active):
        self.email = email
        self.age = age
        self.is_active = is_active

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, email):
        if "@" not in email:
            raise ValueError("строка email должна содержать @")
        self.__email = email

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if isinstance(value, int) and value >= 18:
            self.__age = value
        else:
            raise ValueError("Возраст должен быть целым числом больше или равным 18!")

    @property
    def is_active(self):
        return self.__is_active

    @is_active.setter
    def is_active(self, value):
        if not isinstance(value, bool):
            raise ValueError("Is_active только булево")
        self.__is_active = value

    @property
    def json(self):
        return {
            "email": self.__email,
            "age": self.__age,
            "is_active": self.__is_active
        }

test = UserData("olga@test.ru", 43, True)

try:
    test.age = 15
    assert False
except ValueError:
    assert True

try:
    test.email = "obn"
    assert False
except ValueError:
    assert True


