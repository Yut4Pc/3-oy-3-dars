products = {
    "phone": 1000,
    "laptop": 2000,
    "tablet": 800,
    "watch": 500
}

new_products = {}

for nom, narx in products.items():
    new_products[nom] = narx * 0.85

print(new_products)