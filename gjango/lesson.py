


#
# Calam menin atym Aimerim menin familiam  Jorobaeva  men azyr 18 jashtamyn  men navis academiada ocuim    Bizdin uibulodo
# 6 adam jashait men apam,atam,akem,jenem  jana sindim . Atam 55 jashta   apam 50 jashta  akem 29 jashta  jenem 21 jashta
# jana aitkandai men 18 jashtamyn  menin sinsim akemin jana jenemin kyzy Salixa 3 jashta   . Biz bir uibulo bolgonubuz menenu
# bary byzdyn famuilia byz arbashka misaly meniki Jorobaeva apamky Shamdanova   atamky Toktobaev   akemki  abdushukur  uluu
# jenemki ergeshovsa   salixanykty abdushukurova






class Adam:
    def avtor(self):
        return f"avtoruu:Chyngyz.A"

class Bas(Adam):
    def aty(self):
        return "Ki`teptin aty:kyzyl alma"

class Uktoo(Bas):
    def jyl(self):
        return f"chygargan jyly :1982"

a = Uktoo()
print(a.avtor())
print(a.aty())
print(a.jyl())


class Adam:
    def avtor(self):
        return f"\navtoruu:Saule.Dosjan"

class Bas(Adam):
    def aty(self):
        return "Kiteptin aty:Aiyldan  chykkan millioner"

class Uktoo(Bas):
    def jyl(self):
        return f"chygargan jyly :2023"

a = Uktoo()
print(a.avtor())
print(a.aty())
print(a.jyl())


class Adam:
    def avtor(self):
        return f"\navtoruu:Chyngyz.A"

class Bas(Adam):
    def aty(self):
        return "Kiteptin aty:Kyzyl joluk jaljalym"

class Uktoo(Bas):
    def jyl(self):
        return f"chygargan jyly :1990"
a = Uktoo()
print(a.avtor())
print(a.aty())
print(a.jyl())
pass
num = input('avtoru:')
numm = input('kiteptin aty:')
mun = input('chugargan jyly:')

print(num)
print(numm)
print(mun)