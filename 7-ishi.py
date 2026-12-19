students = {
    "Ali": 70,
    "Vali": 85,
    "Sami": 60,
    "Hasan": 95
}

new_students = {}

for ism, ball in students.items():
    if ball >= 80:
        new_students[ism] = ball

print(new_students)