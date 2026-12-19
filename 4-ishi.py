user = {
    "name": "Vali",
    "age": 19,
    "city": "Fergana"
}

key = input("Kalit nomini kiriting: ")

if key in user:
    print(user[key])
else:
    print("Bunday kalit mavjud emas!")