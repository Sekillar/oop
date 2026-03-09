from pydoc import pager


class BasePage:
    def open(self, url: str):
        print(f"Открываем страницу {url}")

    def click(self, element_name):
        print(f"Клик по элементу {element_name}")

class LoginPage(BasePage):
    def login(self, username: str, password: str):
        print(f"Вход в аккаунт:\nlogin: {username}\npassword: {password}")

    def click(self, element_name):
        print(f"Клик по элементу на странице входа {element_name}")

class CartPage(BasePage):
    def checkout(self):
        print("Оформление заказа")

login_page = LoginPage()
login_page.open("google.com")
login_page.click("log in")
login_page.login("test", "1234")

cart_page = CartPage()
cart_page.open("/cart")
cart_page.click("Добавить в заказ")
