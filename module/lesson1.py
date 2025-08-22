# ubakyttar
# import datetime

# %a 	        Weekday, short version 	                        Wed
# %A 	        Weekday, full version 	                        Wednesday
# %w 	        Weekday as a number 0-6, 0 is Sunday          	3
# %d 	        Day of month 01-31                           	31
# %b 	        Month name, short version                      	Dec
# %B 	        Month name, full version 	                    December
# %m 	        Month as a number 01-12 	                    12
# %y 	        Year, short version, without century        	18
# %Y 	        Year, full version                          	2018
# %H 	        Hour 00-23 	                                    17
# %I 	        Hour 00-12 	                                    05

# %M 	        Minute 00-59 	                                41
# %S        	Second 00-59 	                                08
# %f 	        Microsecond 000000-999999                   	54







# from datetime import datetime, timedelta
#
#
# def тулган_күнгө_убакыт():
#
#     num = input("Туулган күнүңдү жаз (формат: КҮН-АЙ-ЖЫЛ): ")
#
#     try:
#
#         туулган_күн = datetime.strptime(num , "%d-%m-%Y")
#
#
#         азыр = datetime.now()
#
#         быйыл_тууган_күн = туулган_күн.replace(year=азыр.year)
#
#         if быйыл_тууган_күн < азыр:
#             быйыл_тууган_күн = быйыл_тууган_күн.replace(year=азыр.year + 1)
#
#
#         калган = быйыл_тууган_күн - азыр
#
# #
#         күндөр = калган.days
#         жума = күндөр // 7
#         ай = күндөр // 30
#         секунд = калган.total_seconds()
#         саат = int((секунд // 3600)//24)
#         минута = int((секунд % 3600) // 60)
#         секунд = int(секунд % 60)
#
#         print("\n Туулган күнүңө калган убакыт:")
#         print(f"   {ай} ай")
#         print(f"   {жума} жума")
#         print(f"  {күндөр} күн")
#         print(f"  {саат} саат, {минута} минута, {секунд} секунда")
#
#     except ValueError:
#         print("❗ Формат туура эмес. Кайрадан ушул форматта жаз: КҮН-АЙ-ЖЫЛ (мисалы: 10-08-2005)")
#
#
#
# тулган_күнгө_убакыт()











# зд1
# from datetime import datetime, timedelta
# def num ():
#     """
#
#     :param x: senin jylyny jashyny taap beret
#     :return:
#     """
# num1 = int(input('jylyny jaz:'))
# print(2025-num1)






# # зд2
# from datetime import datetime, timedelta
# def merim (z,x):
#     if z>x:
#         print(f"{z} {x}-tan chon")
#     elif z<x:
#         print(f"{z} {x}-ten kichine")
#     else:
#         print('datalar   birdei')
# num = merim ("2023-08-21","2025-01-28")
# print(num)
#




# # зд   4
# from datetime import datetime, timedelta
# now =  datetime.now()
# print(now.strftime('%A-%H-%Y'))
# num = datetime (2025,7,28)
# print(num)






# # зд6
# from datetime import date
#
# # Туулган күндөр тизмеси
# туулган_күндөр = [
#     {"аты": "merim", "күн": 22, "ай": 7},
#     {"аты": "Эрмек", "күн": 5, "ай": 8},
#     {"аты": "Нуржан", "күн": 1, "ай": 1},
# ]
#
# def birthday(x):
#     бүгүн = date.today()
#     barby = False
#
#     for i in x:
#         if i ["күн"] == бүгүн.day and i ["ай"] == бүгүн.month:
#             print(f"Бүгүн {i ['аты']}нын туулган күнү! 🎉")
#             barby = True
#
#     if not barby:
#         print("Бүгүн эч кимдин туулган күнү жок.")
#
# birthday (туулган_күндөр)
#
#
#



# зд7
# from datetime import datetime
#
# бош_эместер = [
#     "2025-07-25",
#     "2025-08-01",
#     "2025-08-05",
#     "2025-07-22",
#     "2025-07-28",
# ]
#
# def брондолгонбу(дата: str, тизмеси: list):
#
#     try:
#         datetime.strptime(дата, "%Y-%m-%d")
#     except ValueError:
#         print(" Формат туура эмес! Формат: ГГГГ-ММ-ДД (мис: 2025-08-01)")
#         return None
#
#     return дата in тизмеси
#
# датаны_текшер = input("Брондолгонун текшерүү үчүн датаны киргиз (ГГГГ-ММ-ДД): ")
#
# if брондолгонбу(датаны_текшер, бош_эместер):
#     print(" Бул дата БРОНДОЛГОН.")
# else:
#     print(" Бул дата БОШ. Брондосо болот.")
#
#
























































































