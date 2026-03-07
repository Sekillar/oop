import time


class Card:
    def __init__(self, card_number: str):
        self.__card_number = card_number

    @property
    def card_number(self):
        numbers_to_be_substituted = self.__card_number[:12]
        numbers_to_be_substituted = "*" * len(numbers_to_be_substituted)
        numbers_to_be_left = self.__card_number[-4:]
        encoded_card_number = numbers_to_be_substituted + numbers_to_be_left
        return encoded_card_number

    @card_number.setter
    def card_number(self, encoded_card_number):
        if len(encoded_card_number) != 16 or not encoded_card_number.isdigit():
            raise ValueError(f"Номер карты должен быть из 16 цифр, дано: {len(encoded_card_number)}")
        self.__card_number = encoded_card_number

    @card_number.deleter
    def card_number(self):
        current_time = time.strftime("%Y:%m:%d %H:%M")
        print(f"[LOG] {current_time} "
              f"Удален номер карты {self.__card_number}")
        del self.__card_number

test = Card("1234567897910499")
test.card_number
# del test.card_number

assert test.card_number == "************0499"

try:
    test.card_number = "123"
    assert False
except ValueError:
    assert True


