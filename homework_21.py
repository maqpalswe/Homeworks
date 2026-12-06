#1.
try:
    yosh = int(input("Yoshingizni kiriting: "))
    print("Sizning yoshingiz:", yosh)

except ValueError:
    print("Iltimos, yoshni faqat son bilan kiriting!")

#2.
try:
    a = float(input("1-san: "))
    b = float(input("2-san: "))

    natije = a / b

    print("Natije:", natije)

except ZeroDivisionError:
    print("Qátelik: Sandi nolge bóliw múmkin emes!")

except ValueError:
    print("Qátelik: Tek san kiritiń!")

#3.
meweler = ["alma", "banan", "anar", "juzim", "shaftoli"]

try:
    index = int(input("Index kiritiń: "))

    print("Siz tańlaǵan mewe:", meweler[index])

except IndexError:
    print("Bunday index joq! 0 den 4 ke shekem san kiritiń.")

except ValueError:
    print("Qátelik: Tek san kiritiń!")

#4.
try:
    jil = int(input("Tuwılǵan jılıńız: "))

    jas = 2026 - jil

    if jil > 2026:
        print("Tuwılǵan jıl nadurıs!")
    else:
        print("Sizdiń jasińiz:", jas)

except ValueError:
    print("Qátelik: Jıldı san menen kiritiń!")

#5
qiymatlar = ['a', '3', '4', '0', 'a']

for element in qiymatlar:
    try:
        san = int(element)

        natije = 100 // san

        print("100 //", san, "=", natije)

    except ValueError:
        print(element, "- INT qa ótkeriw múmkin emes!")

    except ZeroDivisionError:
        print("Nolge bóliw múmkin emes!")

    # Qáte bolsa, keyingi elementke ótedi
        continue
















