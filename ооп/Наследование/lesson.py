
# # zd1
# class dog :
#     def basuu (self):
#         return "it jn myshyk  basat"
#
# class Bas(dog):
#     def uruu (self):
#         return "it uroot"
# class miau (Bas):
#     def myshyk (self):
#         return "myshyk миалойm"
#
# a = miau ()
# print(a.basuu())
# print(a.uruu())
# print(a.myshyk())






# zd2
# class car  :
#     def marka  (self):
#         return "mashyna   marka   sanata "
#
# class jyl (car ):
#     def Jyly (self):
#         return "chygarylgan jyly  2018 "
# class abiom  (jyl):
#     def Abiom  (self):
#         return "abiomu  2.8"
#
# a = abiom ()
# print(a.marka())
# print(a.Jyly())
# print(a.Abiom())





# zd3
# class frukt:
#     def jepkoiuu(self):
#         return f'momojemishti jep koidu'
# class alma (frukt):
#     def jeee(self):
#         return f'almany jedi '
# a = alma()
# print(a.jeee())



























"""
ООП- обьектно ориентированное программирование:
                                                Инкапсуляция;
                                                Полиморфизм;
                                                Наследование;

                Наследование
                     /\
        родительский>||<дочерний
"""
"""
(def) snake_case - hello_world
(class) CamelCase - HelloWorld
"""

class Adam:
    def koruu(self):
        return "Adam karap jatat"

class Bas(Adam):
    def basuu(self):
        return "Adam basyp bara jatat"

class Uktoo(Bas):
    def uktoo(self):
        return "Adam uktap jatat"

a = Uktoo()
print(a.basuu())



class Person:
    def __init__(self, name: str):
        self.name = name

    def my_name(self):
        print(f"Menin atym {self.name}")

class Student(Person):
    def study(self):
        print(f"{self.name} okup jatat")

class Balam(Person):
    def __init__(self):
        super().__init__('Jer ui')

    def my_name(self):
        return f'Мен атамдын {self.name}, алдым'



s = Student("Asan")
balam = Balam()
print(balam.my_name())
s.my_name()
s.study()








# ertenkige
# inkizapsuliatcia
























