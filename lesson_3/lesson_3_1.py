"""
assert условие, комментарий
"""

# def avg(lst: list):
#     assert len(lst) > 0, (
#         "Список не иммет элементов для вычисления среднего значения\n"
#         f"Переданный список: {lst}"
#     )
#
#     return round(sum(lst)/len(lst), 2)
#
# lst_1 = [12, 34, 556]
# lst_2 = []
#
# print(avg(lst_2))

response = {'balance': 200, 'token': 'gsfkognwro'}

def check_token(response):
    assert 'token' in response, "Токен отсутсвует в ответе от сервера"

check_token(response)