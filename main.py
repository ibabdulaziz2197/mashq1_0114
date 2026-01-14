# 1
a = int(input("summa kirit: "))
if a < 0:
    if a < 50000:
        print("Chegirma yo‘q")
    elif a < 10000:
        print("5% chegirma")
    elif a < 20000:
        print("10 chegirma")
    elif a < 2000:
        print("15 chegirma")
else:
    print("manfiy san yoq")




# 2
rang = input("Chiroq rangini kiriting")
if rang == "qizil":
    print("To‘xtang")
elif rang == "sariq":
    print("Tayyorlaning")
elif rang == "yashil":
  print("Yuring")

# 3

soat = int(input("Hozirgi soatni kiriting : "))


if 6 <= soat <= 11:
    print("Ertalabgi dori")
elif 12 <= soat <= 17:
    print("Kunduzgi dori")
elif 18 <= soat <= 23:
    print("Kechki dori")
elif 0 <= soat <= 5:
    print("Hozir dori ichish kerak emas")
else:
    print("Notogri soat kiritildi")

# 4

harorat = float(input("Hozirgi haroratni kiriting : "))

if harorat < 0:
    print("Qalin palto qolqop kiying")
elif harorat < 15:
    print("Jaket kiying")
elif harorat < 25:
    print("Futbolka yetarli")
else:
    print("Yengil kiyim soyabon oling")

# 5

sinf = int(input("O‘quvchi sinfini kiriting : "))
ogirlik = float(input("Sumka og‘irligini kiriting : "))


if 1 <= sinf <= 4 and ogirlik > 2:
    print("Ogi kamaytiring")
elif 5 <= sinf <= 9 and ogirlik > 4:
    print("Ogir kamaytiring")
else:
    print("Normal")
