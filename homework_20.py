#1.
son = 1

# 1 den 10 ǵa shekem
while son <= 10:
    print(son)
    son = son + 1

#2.
son = 1

# 1 den 20 ǵa shekem jup sanlar
while son <= 20:
    if son % 2 == 0:
        print(son)
    son = son + 1

#3.
son = 1

# 1 den 5 ke shekem
while son <= 5:
    print(son, "ning kvadrati:", son * son)
    son = son + 1

#4.
son = 10

# 10 dan 1 ge shekem keri sanaw
while son >= 1:
    print(son)
    son = son - 1

#5.
# Paydalaniwshidan san soraw
while True:
    son = int(input("Son kiriting: "))

    if son > 0:
        print("Musbat son")
    elif son < 0:
        print("Manfiy son")
    else:
        print("Dastur tugadi!")
        break

#6.
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]

# Isimlerdi tekseriw
for name in names:
    if name == "Sardor":
        break
    print(name)
#7.
numbers = [5, -3, 8, -1, 10, 4]

# Manfiy sanlardi ótkeriw
for num in numbers:
    if num < 0:
        continue
    print(num)

#8.
numbers = [10, 20, 30, 50, 40, 15]
total = 0

# Sanlardi izbe-iz qosıw
for num in numbers:
    total = total + num
    print(total)

    if total > 100:
        print("Yig'indi 100 dan oshdi!")
        break
#9.
# Menu qayta-qayta shigadi
while True:
    print("1. Salom")
    print("2. Chiqish")

    tanlov = input("Tanlang: ")

    if tanlov == "1":
        print("Salom!")

    elif tanlov == "2":
        print("Dastur tugadi!")
        break

#10.
sonlar = [10, -5, 20, 0, 30, -8, 40]

# Sanlardi tekseriw
for son in sonlar:
    if son < 0:
        continue

    if son == 0:
        break

    print(son)












