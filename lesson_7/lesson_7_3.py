"""
Исключение = ошибка, которая возникла во время выполнения
Если ее не обработать, то программа упадет
Поэтому нужно использоват обработку исключений
"""
from urllib3.exceptions import HTTPError

from lesson_3.lesson_3_1 import response

try:
    pass
    """Вызывается код, в котором может быть ошибка"""
except ValueError as e:
    """Отлавливает ошбики ValueError"""
    pass
except TypeError as e:
    """Отлавливает ошбики ValueError"""
    pass
else:
    pass
    """Выполнится, если ошибок нет и не попало в исключения"""
finally:
    pass
    """Выполняется ВСЕГДА, если выше нет рейза или ретерн"""

import requests

BASE_URL = "http://api.hh.ru"

def get_vacancies(base_url):
    try:
        response = requests.get(f"{base_url}/vacancies")
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.HTTPError as e:
        print(f"Возникла ошибка: {e}")
    except ValueError as e:
        print(f"Не удалось получить json")
    except KeyboardInterrupt:
        print("Остановил руками")
    else:
        try:
            resp_for_return = data['item']
        except KeyError as e:
            print(f"Некорректный ключ\nОшибка: {e}")
        else:
            return resp_for_return

resp = get_vacancies(BASE_URL)
print(resp)

"""
Все ошибки наследуются от класса Exception - BaseException - Object
ValueError, TypeError - неверные типы данных
IndexError, KeyError - не нашли ключ или индекс
FileNotFoundError, PermissionError - файловые опреации
Timeout, ConnectionError, HTTPError - при работе с requests
KeyboardInterrupt - если руками остановил работу кода
"""


