#
a = int(input('Введите число :'))
b = int(input('Введите число :'))
c = int(input('Введите число :'))
if a==b==c:
    print("Все числа одинаковые")
elif a==b or a==c or b==c:
    print("Два числа одинаковые")
else:
    print("Все числа разные")