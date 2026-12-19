students = {"Ali": 75, "Vali": 90, "Sami": 45, "Hasan": 85, "Olim": 55, "Karim": 95}

soni = 0
for ism in students.keys():
    soni += 1
print("O'quvchilar soni:", soni)

umumiy_ball = 0
for ball in students.values():
    umumiy_ball += ball
print("Umumiy ball:", umumiy_ball)

ortacha = umumiy_ball / soni
print("O'rtacha ball:", round(ortacha, 2))

otganlar = students.copy()
for ism in list(otganlar.keys()):
    if otganlar.get(ism) < 60:
        otganlar.pop(ism)
print("60 va undan yuqori ball olganlar:", otganlar)

eng_yaxshi_ism = None
eng_yuqori_ball = 0
for ism, ball in students.items():
    if ball > eng_yuqori_ball:
        eng_yuqori_ball = ball
        eng_yaxshi_ism = ism
print("Eng yuqori ball olgan o'quvchi:", eng_yaxshi_ism, "-", eng_yuqori_ball)