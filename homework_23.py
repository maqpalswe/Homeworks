#1.
def salomlash(ism):
    print("Assalomu alaykum,", ism + "!")
    print("Bankomatimizga xush kelibsiz.")

# Функцияны 3 рет шақырамыз
salomlash("Dilnoza")
salomlash("Sardor")
salomlash("Kamola")

#2.
def komissiya_hisobla(summa, foiz=1):
    return summa * foiz / 100

print(komissiya_hisobla(200_000))
print(komissiya_hisobla(200_000, foiz=2))

#3.
def pin_tekshir(kiritilgan, togri="1234"):  # Функция, PIN кодты тексереди
    natija = kiritilgan == togri  # Еки PIN кодты салыстырады
    return natija  # Нәтийжени қайтарады

print(pin_tekshir("1234"))  # Аргумент: 1234
print(pin_tekshir("4321"))  # Аргумент: 4321

#4.
def yech(balans, summa):
    if summa > balans:
        return "Mablag' yetarli emas"
    else:
        return balans - summa

print(yech(300_000, 120_000))
print(yech(50_000, 80_000))

#5.
def tushgan_pul(harakatlar):
    jami = 0

    for pul in harakatlar:
        if pul > 0:
            jami = jami + pul

    return jami

print(tushgan_pul([50_000, -20_000, 100_000, -5_000, 30_000]))


#6.
kurslar = {"USD": 12_000, "EUR": 13_000, "RUB": 100}

def ayirboshlash(summa, valyuta="USD"):
    return summa / kurslar[valyuta]

print(ayirboshlash(120_000))
print(ayirboshlash(65_000, "EUR"))
print(ayirboshlash(5_000, "RUB"))

#7.
def pin_urinish(pinlar, togri_pin="1234"):
    for i in range(len(pinlar)):
        if pinlar[i] == togri_pin:
            print("Kirdingiz! Urinish: " + str(i + 1))
            return "Karta ochildi"

    return "Karta bloklandi"

print(pin_urinish(["1111", "0000", "1234"]))
print(pin_urinish(["1111", "2222", "3333"]))

#8.
def summa_kirit(matn):
    try:
        summa = int(matn)

        if summa <= 0:
            return "Summa musbat bo'lishi kerak"

        return summa

    except ValueError:
        return "Faqat raqam kiriting!"

print(summa_kirit("50000"))
print(summa_kirit("abc"))
print(summa_kirit("-100"))

#9.
# Комиссия функциясы
def chek_chiqar(summa, komissiya=1_000):
    jami = summa + komissiya
    print("Jami:", jami)
    return jami

# Функцияны шақырамыз
natija = chek_chiqar(50_000)

print("Hisobdan yechildi:", natija)


#10.
# PIN кодты тексериў функциясы
def pin_tekshir(hisob, pin):
    return hisob["pin"] == pin


# Балансты көрсетиў функциясы
def balans_korsat(hisob):
    return "Balans: " + str(hisob["balans"]) + " so'm"


# Пул шешиў функциясы
def pul_yech(hisob, summa, komissiya=1_000):
    jami = summa + komissiya

    if hisob["balans"] >= jami:
        hisob["balans"] = hisob["balans"] - jami
        return "Berildi: " + str(summa) + " so'm"
    else:
        return "Rad etildi: mablag' yetarli emas"


# Бас банкомат функциясы
def bankomat(hisob, pin, amallar):

    if not pin_tekshir(hisob, pin):
        print("PIN noto'g'ri!")
        return

    for amal in amallar:

        if amal[0] == "balans":
            print(balans_korsat(hisob))

        elif amal[0] == "yech":
            print(pul_yech(hisob, amal[1]))


# Есап ашыў
hisob = {"pin": "4321", "balans": 300_000}

# Әмеллер дизими
amallar = [
    ("balans", 0),
    ("yech", 100_000),
    ("yech", 250_000),
    ("balans", 0)
]

# Банкоматты шақырыў
bankomat(hisob, "4321", amallar)
bankomat(hisob, "1111", [("balans", 0)])                                    









