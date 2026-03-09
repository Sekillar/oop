class LengthValidator:
    def __init__(self, min_str_length, max_str_length):
        self.min_str_length = min_str_length
        self.max_str_length = max_str_length

    def __call__(self, my_str: str):
        if self.max_str_length >= len(my_str) >= self.min_str_length:
            return True
        else:
            raise ValueError("Длина введенной строки не соответствует ожиданиям!\n"
                             f"Диапазон от {self.min_str_length} до {self.max_str_length}\n"
                             f"Длина переданной строки: {len(my_str)}")

validator = LengthValidator(3, 10)
print(validator("python"))
print(validator("hi"))

