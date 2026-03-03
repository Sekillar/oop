from logging import setLogRecordFactory


class User:
    def __init__(self, login: str, password: str):
        self.__login = login
        self.__password = password

    def set_credentials(self, login, password):
        if isinstance(login, str) and isinstance(password, str):
            self.__login =  login
            self.__password = self.__encrypt_password(password)
        else:
            raise TypeError("Login and password must be strings")

    def get_credentials(self):
        return self.__login, self.__password

    def check_password(self, password):
        return self.__password == self.__encrypt_password(password)

    def __encrypt_password(self, password):
        return password.upper()

a = User("olgd", "fdmgl")
print(a.get_credentials())

a.__login = "hacker"
print(a.get_credentials())

