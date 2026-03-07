class LoginForm:
    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, value: str):
        self._username = value
        print("[LOG] username изменён")

form = LoginForm()
form.username = "admin"  # выводит лог
print(form.username)     # "admin"