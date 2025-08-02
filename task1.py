from random import choice

def bosh_doska_hosil_qil():
    return [[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]]

def doskani_korsat(doska):
    print("+-------+-------+-------+")
    for qator in doska:
        print("|       |       |       |")
        print(f"|  {str(qator[0]).center(3)}  |  {str(qator[1]).center(3)}  |  {str(qator[2]).center(3)}  |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

def bosh_maydonlar(doska):
    bosh = []
    for qator in doska:
        for element in qator:
            if isinstance(element, int):
                bosh.append(element)
    return bosh

def foydalanuvchi_tanlasin(doska):
    bosh = bosh_maydonlar(doska)
    while True:
        try:
            tanlov = int(input("Bo'sh katakchani raqamini kiriting (1-9): "))
            if tanlov in bosh:
                for i in range(3):
                    for j in range(3):
                        if doska[i][j] == tanlov:
                            doska[i][j] = 'O'
                break
            else:
                print("Notog'ri tanlov! Iltimos, bo'sh katakchani tanlang.")
        except ValueError:
            print("Faqat raqam kiriting!")

def kompyuter_tanlasin(doska):
    bosh = bosh_maydonlar(doska)
    if bosh:
        tanlov = choice(bosh)
        for i in range(3):
            for j in range(3):
                if doska[i][j] == tanlov:
                    doska[i][j] = 'X'
                    return

def golib_bormi(doska, belgi):
    for i in range(3):
        if all(doska[i][j] == belgi for j in range(3)):
            return True
        if all(doska[j][i] == belgi for j in range(3)):
            return True
    if all(doska[i][i] == belgi for i in range(3)):
        return True
    if all(doska[i][2 - i] == belgi for i in range(3)):
        return True
    return False

def main():
    doska = bosh_doska_hosil_qil()
    doskani_korsat(doska)

    while True:
        foydalanuvchi_tanlasin(doska)
        doskani_korsat(doska)
        if golib_bormi(doska, 'O'):
            print("🎉 Tabrigim, Siz yutdingiz!")
            break
        elif not bosh_maydonlar(doska):
            print("🤝 O'yin durang bilan tugadi!")
            break

        kompyuter_tanlasin(doska)
        doskani_korsat(doska)
        if golib_bormi(doska, 'X'):
            print("💻 Kompyuter yutdi!")
            break
        elif not bosh_maydonlar(doska):
            print("🤝 O'yin durang bilan tugadi!")
            break

if __name__ == "__main__":
    main()
