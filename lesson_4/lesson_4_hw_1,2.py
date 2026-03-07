class SecureData:
    def __init__(self, secret):
        self.__secret = secret

    def __getattribute__(self, name):
        if name == "__secret":
            raise ValueError("Нельзя дотянуться до атрибута __secret напрямую")
        return object.__getattribute__(self, name)

    def get_secret(self):
        return self.__secret

    def __setattr__(self, name, value):
        if name == "token":
            raise ValueError("Нельзя создавать атрибут токен")
        return object.__setattr__(self, name, value)


data = SecureData("пароль123")
# print(data.__secret)      # ошибка
print(data.get_secret())  # "пароль123"
data.other_attr = 1
data.token = 1