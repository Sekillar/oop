class TestUser:
    def __init__(self, user_id, name, email):
        self.name = name
        self.user_id = user_id
        self.email = email

    def __repr__(self):
        return f"<TestUser id={self.user_id}, name='{self.name}', email='{self.email}'>"

user = TestUser(12, "Daniil", "daniil@example.com")
print(user)