#1.
login = "admin"

# Login duris ekenin tekseriw
if login == "admin":
    print("Xosh kelipsiz!")
else:
  print("Login qáte!")

#2.
num = -15

# San ulken, kishi yamasa nol ekenin tekseriw
if num > 0:
    print("Ulken")
elif num < 0:
    print("Kishi")
else:
    print("Nol")

#3.
num = 24

# Jup yamasa taq ekenin tekseriw
if num % 2 == 0:
    print("Jup san")
else:
    print("Taq san")

#4.
age = 16

# Jasin tekseriw
if age <= 12:
    print("Bala")
elif age <= 17:
    print("Jas ósprim")
elif age <= 59:
    print("Úlken")
else:
    print("Kekse")

#5.
txt = "Programming"

# Tekst uzinligin tekseriw
if len(txt) > 10:
    print("Uzun tekst")
elif len(txt) > 5:
    print("Ortacha tekst")
else:
    print("Qisqa tekst")

#6.
temp = 28

# Temperaturanı tekseriw
if temp < 0:
    print("Suwiq")
elif temp <= 20:
    print("Salqin")
elif temp <= 35:
    print("Jilli")
else:
    print("Issi")

#7.
fruits = ["Olma", "Anor", "Uzum", "Banan"]

# List elementleri sanin tekseriw
if len(fruits) > 5:
    print("Kóp element")
elif len(fruits) >= 3:
    print("Ortacha")
else:
    print("Kem element")

#8.
parol = "python12345"

# Parol uzinligin tekseriw
if len(parol) >= 12:
    print("Kúshli parol")
elif len(parol) >= 8:
    print("Ortacha parol")
else:
    print("Kuchsiz parol")

#9.
numbers = [10, 20, 30, 15]

# Sanlardi qosip shigiw
total = sum(numbers)

if total > 100:
    print("Ulken")
elif total > 50:
    print("Ortacha")
else:
    print("Kishi qosindi")

#10.
login = "admin"
parol = "12345"

# Aldin login tekseriledi
if login == "admin":
    if parol == "12345":
        print("Xosh keldińiz!")
    else:
        print("Parol naduris!")
else:
    print("Login xato!")

#11.
product = True
price = 150000

# Product bar ekenin tekseriw
if product:
    if price > 100000:
        print("Qimmat mahsulot")
    else:
        print("Arzan mahsulot")
else:
    print("Mahsulot mavjud emas")

#12.
username = "python"
password = "123456"
role = "admin"

# Login hám paroldi tekseriw
if username == "python":
    if password == "123456":
        if role == "admin":
            print("Admin panel")
        else:
            print("Ápiwayı paydalaniwshı")
    else:
        print("Parol naduris")
else:
    print("Paydalaniwshi tabilmadi")

#13.
numbers = [2, 5, 8, 11, 14]

# Hár bir sandi tekseriw
for num in numbers:
    if num % 2 == 0:
        print(num, "- Jup")
    else:
        print(num, "- Taq")

#14.
numbers = [10, -5, 0, 25, -8]

# Sanlardi tekseriw
for num in numbers:
    if num > 0:
        print(num, "- Musbat")
    elif num < 0:
        print(num, "- Manfiy")
    else:
        print(num, "- Nol")

  #15.
  fruits = ["Olma", "Banan", "Uzum", "Olma"]

# Miywelerdi tekseriw
for fruit in fruits:
    if fruit == "Olma":
        print(fruit, "- Qizil meva")
    elif fruit == "Banan":
        print(fruit, "- Sariq meva")
    else:
        print(fruit, "- Boshqa meva")

#16.
names = ["Ali", "Muhammad", "Vali", "Abdulloh"]

# Isimler uzinligin tekseriw
for name in names:
    if len(name) > 7:
        print(name, "- Uzun ism")
    elif len(name) > 4:
        print(name, "- Ortacha ism")
    else:
        print(name, "- Qisqa ism")

#17.
students = ["Vali", "Sardor", "Aziz"]

# Ali bar yamasa joqligin tekseriw
if "Ali" in students:
    print("Ali allaqashan mavjud")
else:
    students.append("Ali")
    print("Ali qo'shildi")

print(students)

#18.
fruits = ["Olma", "Banan", "Uzum", "Anor"]

# Banan bar ekenin tekseriw
if "Banan" in fruits:
    fruits.remove("Banan")
    print("Banan o'chirildi")
else:
    print("Banan topilmadi")

print(fruits)

#19.
names = ["Ali", "Vali", "Abdulloh", "Jo", "Sardor"]

# Uzınlıǵı 3 yamasa kishirek isimlerdi óshiriw
for name in names[:]:
    if len(name) <= 3:
        names.remove(name)

print(names)

#20.
logins = ["user", "admin", "test"]
passwords = ["111", "12345", "222"]

# Hár bir logindi tekseriw
for i in range(len(logins)):
    if logins[i] == "admin":
        if passwords[i] == "12345":
            print("Admin tizimga kirdi")
        else:
            print("Admin paroli xato")
    else:
        print("Oddiy foydalanuvchi")

#21.
names = ["Ali", "Muhammad", "Sardor", "Abdulloh"]
result = []

# Isimler uzinligin tekseriw
for name in names:
    if len(name) >= 8:
        print(name, "- Juda uzun ism")
        result.append(name)
    elif len(name) > 5:
        print(name, "- O'rtacha ism")
    else:
        print(name, "- Qisqa ism")

print(result)

#22.
products = ["Olma", "Banan", "Olma", "Uzum"]
counts = [15, 5, 3, 20]

# Hár bir ónimdi tekseriw
for i in range(len(products)):
    if products[i] == "Olma":
        if counts[i] > 10:
            print("Olma - Olma yetarli")
        else:
            print("Olma - Olma kam")
    else:
        print(products[i], "- Boshqa mahsulot")







