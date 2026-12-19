products = {
    "phone": 500,
    "laptop": 1200,
    "tablet": 300,
    "watch": 150,
    "keyboard": 100
}

eng_arzon = min(products, key=products.get)

print("Eng arzon mahsulot:", eng_arzon)
print("Narxi:", products[eng_arzon])