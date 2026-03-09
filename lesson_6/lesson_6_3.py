class BasePage(object):
    def __init__(self):
        self.base_url = "http://google.com"
        print("Иницизализация BasePage")

    def open(self, url: str):
        print(f"Открываем страницу {url}")

    def click(self, element_name):
        print(f"Клик по элементу {element_name}")

class LoginPage(BasePage):
    def __init__(self):
        super().__init__()
        print("Инициализация LoginPage")

    def login(self, username: str, password: str):
        print(f"Вход в аккаунт:\nlogin: {username}\npassword: {password}")

    def click(self, element_name):
        super().click(element_name)
        print(f"Клик по элементу на странице входа {element_name}")

lp = LoginPage()
lp.click("кнопка")

"""
Расширение - 
Переопределение - 
"""