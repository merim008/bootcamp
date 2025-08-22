"""
Jorobaeva Aimeerim
"""

"1. Что такое объектно-ориентированное программирование (ООП) и какие основные концепции ООП вы можете назвать?"
# ооп->обьектно   arientirovannoe   programmirovanie
# 1-nasledovanie
# 2-polimarfizm
# 3-inkapculiatsa
# 4-abstraksia ABC

"2. Как создать класс в Python, и что представляют собой атрибуты и методы класса?"
"Pythonдо классты кантип түзүүгө болот жана класс атрибуттары жана ыкмалары деген эмне?"
# atribut -obektke  tiesheluu malymat :misaly   aty jashy tuulgan jeri
# ykmasy - obekt atkara turgan   funksia  myndaicha aitkanda basyp chyguu

"3. Pythonдогу класс менен объекттин (класстын инстанциясы) ортосунда кандай айырма бар"
# class bul kandaidyr bir abiekterdi tuuzot
# obekt atribut je funksia bolorun anyktaiyt

"4. OOPдо инкапсуляция деген эмне? Pythonдо инкапсуляциянын кандай ыкмалары бар?"
# public (name) Каалаган жерден коомдук жеткиликтүү
# _protected (_name) Корголгон Класс/подкласстардан тышкаркы кирүү үчүн сунушталбайт
# __private (__name)  эсебинен жеке «Жашыруун» name mangling
#
#
# Инкапсуляция = мүмкүндүк башкаруу + маалыматтарды коргоо.


"5. Pythonдо мурасты түзүү үчүн кандай ачкыч сөздөр колдонулат жана ал кантип иштейт?"
# super().__init__ achkych koldonulat



"6. Полиморфизм деген эмне? Ал Pythonдо кантип ишке ашырылат?"

# Полиморфизм сөзү көп формалар дегенди билдирет
# ал эми программалоодо ал көптөгөн объекттерде же
# класстарда аткарыла турган бир эле аталыштагы методдорду/функцияларды/операторлорду билдирет




"1-Банк эсебинин көйгөйү: Банк эсебинин классын түзүңүз, анда баланстын атрибуттары жана депозитке салуу жана алуу ыкмалары бар."
" Каражаттын суммасын учурдагы баланстан ашпашы үчүн чектеңиз."



# class Bank:
#     def __init__(self,x):
#         self.balance = x
#
#     def deposit(self, num):
#         if num > 0:
#             self.balance += num
#             print(f" салынды: {num} сом. Жаңы баланс: {self.balance} сом.")
#
#     def jany(self, z):
#             self.balance -= z
#             print(f"Алып салды: {z} сом. Жаңы баланс: {self.balance} сом.")
#
#     def get_balance(self):
#         return self.balance
#
#
#
# b  = Bank(1000)
# b.deposit(500)
# b .jany(300)
# print(f"азыркы баланс: {b .get_balance()} сом")
#




"2-Аталышы, автору жана жарыяланган жылы менен Китеп классын түзүңүз. Китеп жөнүндө маалыматты көрсөтүү ыкмаларын түзүңүз."
" Андан кийин китептердин тизмесин түзүп, китептерди автор же жарык көргөн жылы боюнча издөө ыкмасын ишке ашырыңыз."
# class Book:
#     def __init__(self, title, author, year):
#         self.title = title
#         self.author = author
#         self.year = year
#
#     def get_info(self):
#         return f"'{self.title}',  {self.author},  {self.year}"
#
# class Library:
#     def __init__(self):
#         self.books = []
#
#     def add_book(self, book):
#         self.books.append(book)
#
#     def search_by_author(self, author_name):
#         return [book for book in self.books if book.author.lower() == author_name.lower()]
#
#     def search_by_year(self, year):
#         return [book for book in self.books if book.year == year]
# #
# library = Library()
#
# library.add_book(Book("kyzyl alma", 'Chyngyz.A', 1952))
# library.add_book(Book("Jamila", "Chyngyz..A", 1869))
# library.add_book(Book("ak keme", "Chyngyz.A", 1877))
# library.add_book(Book("erte kelgen turnalar", "Chyngyz.A", 1949))
#
# # Display all books
# print("Bardyk kitepter:")
# for book in library.books:
#     print(book.get_info())
#
# print("\nChyngyz.A dun kitepteri :")
# for book in library.search_by_author("Leo Tolstoy"):
#     print(book.get_info())
#

"3.  Дүкөндөгү жана себеттеги өнүмдөрдү моделдөө үчүн класстарды түзүңүз."
" Кардар өнүмдөрдү арабага кошуп, жалпы чыгымды эсептей алышы керек."

# class Product:
#     def __init__(self, name):
#         self.name = name
#         self.cart = []
#
#     def num(self, name, sena, shtuk=1):
#         self.cart.append((name, sena, shtuk))
#         print(f"Добавлено: {name} — {sena} сом x{shtuk}")
#
#     def pokazatProduct(self):
#         print(f"\nКорзина покупателя: {self.name}")
#         itog = 0
#         for name, sena, shtuk in self.cart:
#             itogsena = sena * shtuk
#             print(f"{name} — {sena} сом x {shtuk} = {itogsena} сом")
#             itog += itogsena
#         print(f"itogo: {itog} сом")
# customer = Product("merim")
# customer.num ("nan", 35, 4)
# customer.num ("jumurtka", 12, 10)
# customer.num ("alma", 20, 5)
# customer.pokazatProduct()
#
"4. Банк эсебин моделдөө үчүн Банк жана Кардар класстарын түзүңүз."
" Ар бир банк кардарынын бир нече эсеби болушу мүмкүн жана банк жаңы эсептерди ачуу,"
" акча каражаттарын салуу жана акча каражаттарын алуу ыкмаларын карашы керек."

#
# #
# class BankAccount:
#     def __init__(self, balance):
#         self.b = balance
#
#     def deposit(self, amount):
#         self.b += amount
#
#     def withdraw(self, amount):
#         if amount <= self.b:
#             self.b -= amount
#             print(f"ocnurdu {amount} som . balans:{self.b} som")
#         else:
#             print("karajat jetishsiz")
#
# class Customer:
#     def __init__(self, name):
#         self.n = name
#         self.accounts =[]
#
#     def open_accaunt(self, balance=0):
#         a = BankAccount(balance)
#         self.accounts.append(a)
#         print(f"jany esep balans  {balance} som")
#
#     def deposit(self, num , nm):
#         self.accounts[num ].deposit(nm)
#
#     def withdraw(self, num , nm ):
#         self.accounts[num ].withdraw(nm )
# class Bank:
#     def __init__(self, name):
#         self.n = name
#         self.coustomers = []
#
#     def add_coustomers(self, coustomer):
#         self.coustomers.append(coustomer)
#         print(f" {coustomer.n}  {self.n}")
#
#
# b = Bank('Mbank')
# c = Customer('merim')
# b.add_coustomers(c)
# c.open_accaunt(10000)
# c.deposit(0, 500)
# c.withdraw(0, 300)
# c.withdraw(0, 2000)
#
#
#
#






























