# import json
# x =  '{ "name":"merim", "age":18, "city":"New York"}'
# y = json.loads(x)
# print(y["age"])




#
# #
# import json
# x = {
#   "name": "merim",
#   "age": 18,
#   "city": "Bishkek"
# }
# y = json.dumps(x)
# print(y)
# print(json.dumps({"name": "merim", "age": 18}))
# print(json.dumps(["apple", "bananas"]))
# print(json.dumps("hello"))
# print(json.dumps(18))
# print(json.dumps(31.2))
# print(json.dumps(True))
# print(json.dumps(False))
# print(json.dumps(None))









"""
JSON — это формат хранения и обмена данными, который выглядит как обычный текст,
 но имеет чёткую структуру (ключ-значение), похожую на словарь в Python.


Типы данных, которые можно использовать в JSON:

  1)  строки (текст) — "текст"

  2)  числа — 123

  3)  логические значения — true / false

  4)  массивы — []

  5)  объекты — {}


  JSON             PYTHON
true / false     True / False
null             None
строки "..."        строки '...'
объекты {}         словари {}
массивы []         списки []

"""








# zd2
# import json
#
# name = input("Атыңызды жазыңыз: ")
# age = int(input("Жашыңызды жазыңыз: "))
# city = input("Шаарыңызды жазыңыз: ")
#
# user_data = {
#     "name": name,
#     "age": age,
#     "city": city
# }
#
# with open("data.json", "w", encoding="utf-8") as file:
#     json.dump(user_data, file, ensure_ascii=False, indent=4)
#
# print("Маалыматтар data.json файлына сакталды.")








# # zd3
# import json
#
# product_data = {
#     "name": "merim",
#     "price": 750,
#     "in_stock": True
# }
#
# with open('product.json', 'w', encoding='utf-8') as file:
#     json.dump(product_data, file, ensure_ascii=False, indent=4)
#
#
#
#



# # zd4
# import json
# person = {
#     "name": "merim",
#     "age": 18,
#     "city": "Бишкек"
# }
# person_json = json.dumps(person, ensure_ascii=False)
# print("JSON форматы:")
# print(person_json)
# print("\nТип (класс):", type(person_json))
#









# zd5
# import json
# data = '''
# [
#     {"name": "merinm", "age": 18},
#     {"name": "nazik", "age": 17},
#     {"name": "elina ", "age": 15}
# ]
# '''
# students = json.loads(data)
# good_students = [student for student in students if student["age"] >= 17]
# for student in good_students:
#     print(f"{student['name']} — {student['age']}")
#































