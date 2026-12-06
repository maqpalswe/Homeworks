student = {
    "name": "Ali",
    "age": 17,
    "city": "Tashkent"
}

print(student["name"])

#2.
car = {
    "brand": "BMW",
    "year": 2022
}

car["color"] = "blue"

print(car)

#3.
person = {
    "name": "Vali",
    "age": 18,
    "city": "Samarkand"
}

person["age"] = 20

print(person)

#4
user = {
    "username": "admin",
    "password": "12345",
    "email": "admin@gmail.com"
}

del user["password"]

print(user)

#5
fruit = {
    "a": "apple",
    "b": "banana",
    "c": "cherry"
}

for qiymat in fruit.values():
    print(qiymat)

#6.
grades = {
    "Ali": 80,
    "Vali": 90,
    "Hasan": 70,
    "Husan": 100
}

jiyindi = sum(grades.values())

print(jiyindi)

#7
students = {
    "Ali": 75,
    "Vali": 90,
    "Hasan": 65,
    "Husan": 85,
    "Sardor": 95
}

new_students = {}

for name, ball in students.items():
    if ball >= 80:
        new_students[name] = ball

print(new_students)




