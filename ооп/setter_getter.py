# class Person:
#     def __init__(self, name, age ):
#         self._name = name
#         self._age = age
#
#     def get_name(self):
#         return self._name,self._age
#
#     def set_name(self,new_name,new_age):
#         self._name = new_name
#         self._age = new_age
#
# p = Person('meerim',18)
# p.set_name('merim',19)
# print(p.get_name())





# class Person:
#     def __init__(self, name:str, age:int ):
#         self._name = name
#         self._age = age
#
#     def get_name(self):
#         return self._name,self._age
#
#     def set_name(self,new_name:str):
#         self._name = new_name
#
#     def get_name(self):
#         return self._name,self._age
#
#     def set__age(self,age:int):
#         self._age = age
#
# p = Person('meerim',18)
# p.set_name('merim')
# p.set__age(19)
# print(p.get_name())







#
# class Percon:
#     def __init__(self,age:int):
#         self._age = age
#
#
#     @property
#     def age(self):
#         return self._age
#
#
#     @age.setter
#     def age(self,z):
#         self._age  = z
#         if z <= 16:
#             raise TypeError('cen kichinesin')
#         self._age   = z
#
# p = Percon(18)
# p.age = 15
# print(p.age)




# #
# def my_coffe(funk):
#     def sirop(*args,**kwargs):
#         print('coffe do sahar')
#         result = funk(*args,**kwargs)
#         print('coffe c saharam')
#         return sirop()
# @my_coffe
# def ozgoruu():
#     print('sahar')

# vertualnaia    okrujenia








































