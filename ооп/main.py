# import requests
#
# response = requests.get("https://www.google.com")
# print("Код:", response.status_code)








# import requests
#
# def main():
#     url = "https://www.google.com"
#     response = requests.get(url)
#
#     if response.status_code == 200:
#         print("Сайт ийгиликтүү жүктөлдү!")
#     else:
#         print("Ката кетти. Код:", response.status_code)
#
# if __name__ == "__main__":
#     main()







# zd  men tuuraluu malymat

# def write_to_file(filename, text):
#     with open(filename, 'w', encoding='utf-8') as f:
#         f.write(text)
#     print(f"'{filename}' файлына текст жазылды.")
#
# def read_from_file(filename):
#     with open(filename, 'r', encoding='utf-8') as f:
#         content = f.read()
#     return content
#
# def main():
#     file_name = "sample.txt"
#     text = "salam menin atym Meerim.\nmen Jalal-Abad oblasyna karashtuu Ala-Buka raionunda tuulgam.\n2024-jyly  T.Jorobaev atyndagy nomer 9-mektepte  9chu klassty buuturgom.\nAzyrky uchurda Navis.academiada  It pythondo okuim"
#
#     write_to_file(file_name, text)
#     content = read_from_file(file_name)
#     print("Файлдан окулган текст:")
#     print(content)
#
# if __name__ == "__main__":
#     main()






#
#zdkoshunun programmasy
#
# def get_number(prompt):
#     while True:
#         try:
#             value = float(input(prompt))
#             return value
#         except ValueError:
#             print("Сан туура эмес! Кайра аракет кылыңыз.")
#
# def main():
#     print("Кошуу жана Көбөйтүү программасына кош келдиңиз!")
#
#     num1 = get_number("Биринчисин киргизиңиз: ")
#     num2 = get_number("Экинчисин киргизиңиз: ")
#
#     summa = num1 + num2
#     product = num1 * num2
#
#     print(f"{num1} + {num2} = {summa}")
#     print(f"{num1} * {num2} = {product}")
#
# if __name__ == "__main__":
#     main()










# zd  tuulgan kunumu kancha kun kalgany anyktait

# from datetime import datetime
#
# def main():
#     print("Туулган күн эсептөөчүгө кош келиңиз!")
#     birth_input = input("Туулган күнүңүздү киргизиңиз (YYYY-MM-DD форматта): ")
#
#     try:
#         birth_date = datetime.strptime(birth_input, "%Y-%m-%d")
#         today = datetime.today()
#         this_year_birthday = birth_date.replace(year=today.year)
#
#         if this_year_birthday < today:
#             this_year_birthday = this_year_birthday.replace(year=today.year + 1)
#
#         days_left = (this_year_birthday - today).days
#
#         print(f"Туулган күнүңүзгө {days_left} күн калды 🎉")
#
#     except ValueError:
#         print("Туура эмес формат! Датаны YYYY-MM-DD түрүндө киргизиңиз.")
#
# if __name__ == "__main__":
#     main()













#
#
# from datetime import datetime
#
# def calculate_time_left(future_date, now):
#     delta = future_date - now
#
#     total_minutes = int(delta.total_seconds() // 60)
#     total_hours = total_minutes // 60
#     total_days = delta.days
#     weeks = total_days // 7
#     days_left_in_week = total_days % 7
#     months = total_days // 30
#     days_left_in_month = total_days % 30
#
#     return {
#         "months": months,
#         "days_left_in_month": days_left_in_month,
#         "weeks": weeks,
#         "days_left_in_week": days_left_in_week,
#         "hours": total_hours,
#         "minutes": total_minutes
#     }
#
# def main():
#     print("🎂 Туулган күн эсептөөчүгө кош келиңиз!")
#
#     birth_input = input("Туулган күнүңүздү киргизиңиз (YYYY-MM-DD форматта): ")
#
#     try:
#         birth_date = datetime.strptime(birth_input, "%Y-%m-%d")
#         now = datetime.now()
#         next_birthday = birth_date.replace(year=now.year)
#         if next_birthday < now:
#             next_birthday = next_birthday.replace(year=now.year + 1)
#
#         time_left = calculate_time_left(next_birthday, now)
#
#         print("\n🕓 Туулган күнүңүзгө калган убакыт:")
#         print(f"Ай: {time_left['months']} ай, {time_left['days_left_in_month']} күн")
#         print(f"Жума: {time_left['weeks']} жума, {time_left['days_left_in_week']} күн")
#         print(f"Саат: {time_left['hours']} саат")
#         print(f"Мүнөт: {time_left['minutes']} мүнөт")
#
#     except ValueError:
#         print("❗ Туура эмес формат! Датаны YYYY-MM-DD түрүндө киргизиңиз.")
#
# if __name__ == "__main__":
#     main()





























djson








































































































