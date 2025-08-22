# "Инкапсуляция"
# class MBank:
#     def __init__(self, name: str, surname: str):
#         self.name = name
#         self.surname = surname
#         self.__balance = 0
#         self.__Vip = False
#
#     def __verification(self,):
#         self.__Vip = True
#
#     def get_balance(self):
#         return f'Ваш баланс {self.__balance}'
#
#     def set_balance(self, x):
#         self.__balance += x
#         # self.__balance = self.__balance + x
#
#     def get_info(self):
#         return f'Имя: {self.name}\nФамилия: {self.surname}'
#     def magazin(self, y):
#         if self.__balance >= y:
#             if  y <= 100000:
#                 self.__balance -= y
#                 return f'Удача! Ваша покупка составила {y} som'
#             else:
#                 if self.__Vip:
#                     self.__balance = self.__balance - y
#                     return 'balance jetti'
#                 else:
#                     return 'Ваш статус низок'
#         else:
#             return f'Сенин балансын жетпей атат {self.__balance}'
#     def get_vip(self):
#         if self.__Vip:
#             return 'верификатсия'
#         else:
#             self.__verification()
#             return 'otkazano'
# onlain = MBank('jorobaeva','merim')
#
# print(onlain.get_info())
#
# onlain.set_balance(120000)
#
# onlain.get_vip()
#
# print(onlain.get_vip())
#
# print(onlain.magazin(100001))
# print(onlain.get_balance())

























#
#
