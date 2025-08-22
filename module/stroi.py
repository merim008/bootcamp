def koboituu(z,c):
    return z * c


def boluu(s,z):
    return s // z


def koshuu (v,g):
    return v + g


def kemituu (e , r):
    return e - r




#
import  datetime
x = datetime.datetime.now()
print(x)





def password():
    simvol = "!@#$%"
    while True:
        naz = input("сыр соз жаз: ")
        if len(naz) < 8:
            print("кыска!")
            continue
        if "123" in naz or "abc" in naz:
            print("кайталоого болбойт!")
            continue
        if ' ' in naz:
            print("прабел койгонго болбойт")
            continue
        sifry = False
        bykvy = False
        simvoly = False

        for i in naz:
            if i.isdigit():
                sifry = True
            elif i.isalpha():
                bykvy = True
            elif i in simvol:
                simvoly = True

        if not sifry:
            print(" сан жок")
            continue
        if not bykvy:
            print(" тамга жок ")
            continue
        if not simvoly:
            print(" символ жок")
            continue

        print("сыр соз сакталды ")
        break


password()




