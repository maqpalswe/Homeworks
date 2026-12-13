def arzonlar(*narxlar):
    arzon = []

    for narx in narxlar:
        if narx < 10000:
            arzon.append(narx)

    return arzon

print(arzonlar(4000, 15000, 7000))
print(arzonlar(12000))

#2.
def salomlash(ism, vaqt="Xayrli kun"):
    print(vaqt + ", " + ism)

salomlash("Ali")
salomlash("Vali", "Xayrli tong")

#3.
def narx_hisobla(narx, soni=1, aksiya=False):
    """Mahsulotlarning umumiy narxini hisoblaydi."""
    summa = narx * soni

    if aksiya and soni >= 3:
        summa = summa - narx

    return summa

print(narx_hisobla(5000))
print(narx_hisobla(5000, 3))
print(narx_hisobla(5000, 3, True))
print(narx_hisobla(5000, 2, True))

#4
def ortacha(*narxlar):
    """Berilgan narxlarning o'rtachasini hisoblaydi."""
    if len(narxlar) == 0:
        return 0

    jami = 0

    for narx in narxlar:
        jami = jami + narx

    return jami // len(narxlar)

print(ortacha(10000, 20000, 30000))
print(ortacha())

#5
def chek(*narxlar, chegirma=0):
    summa = 0

    for narx in narxlar:
        summa = summa + narx

    return summa - summa * chegirma / 100

print(chek(10_000, 5_000))
print(chek(10_000, 5_000, chegirma=20))

#6
ombor = {"non": 20, "sut": 5}

def sotish(*mahsulotlar, soni=1):
    """Ombordagi mahsulotlarni sotadi."""

    for mahsulot in mahsulotlar:
        try:
            if ombor[mahsulot] >= soni:
                ombor[mahsulot] -= soni
                print(mahsulot, "sotildi, qoldi:", ombor[mahsulot])
            else:
                print(mahsulot, "yetarli emas")

        except KeyError:
            print(mahsulot, "omborda yo'q")


sotish("non", "choy", "olma")
sotish("sut", soni=5)
