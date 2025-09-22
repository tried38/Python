from prettytable import PrettyTable

funk = lambda x: x**3 - 12 * x + 6
funk_1 = lambda x: 3 * x ** 2 - 12
funk_2 = lambda x: 6 * x

vod = []
tab_rows_1 = []
tab_rows_2 = []
tab_rows_3 = []

# Интервал (-4; -3)
a = -4
b = -3
x = -3.5
vod.append("\nИнтервал (-4; -3):")
vod.append(f"Начальные значения а={a}, b={b}")

for i in range(1, 4):
    f_a = funk(a)
    f_b = funk(b)
    f_b_1 = funk_1(b)
    f_a_1 = funk_1(a)
    f_1 = funk_1(x)
    f_2 = funk_2(x)

    if f_1 * f_2 > 0:
        a = a - (f_a * (b - a) / (f_b - f_a))
        b = b - (f_b / f_b_1)
    else:
        a = a - (f_a / f_a_1)
        b = b - (f_b * (b - a) / (f_a - f_b))

    c = abs(b - a)
    vod.append(f"Итерация {i}: a={round(a, 3)}, b={round(b, 3)}, e={round(c, 3)}")
    tab_rows_1.append([i, round(a, 3), round(b, 3), round(c, 3)])

# Интервал (0; 1)
a = 0
b = 1
x = 0.5
vod.append("\nИнтервал (0; 1):")
vod.append(f"Начальные значения а={a}, b={b}")

for i in range(1, 4):
    f_a = funk(a)
    f_b = funk(b)
    f_b_1 = funk_1(b)
    f_a_1 = funk_1(a)
    f_1 = funk_1(x)
    f_2 = funk_2(x)

    if f_1 * f_2 > 0:
        a = a - (f_a * (b - a) / (f_b - f_a))
        b = b - (f_b / f_b_1)
    else:
        a = a - (f_a / f_a_1)
        b = b - (f_b * (b - a) / (f_a - f_b))

    c = abs(b - a)
    vod.append(f"Итерация {i}: a={round(a, 3)}, b={round(b, 3)}, e={round(c, 3)}")
    tab_rows_2.append([i, round(a, 3), round(b, 3), round(c, 3)])

# Интервал (3; 4)
a = 3
b = 4
x = 3.5
vod.append("\nИнтервал (3; 4):")
vod.append(f"Начальные значения а={a}, b={b}")

for i in range(1, 4):
    f_a = funk(a)
    f_b = funk(b)
    f_b_1 = funk_1(b)
    f_a_1 = funk_1(a)
    f_1 = funk_1(x)
    f_2 = funk_2(x)

    if f_1 * f_2 > 0:
        a = a - (f_a * (b - a) / (f_b - f_a))
        b = b - (f_b / f_b_1)
    else:
        a = a - (f_a / f_a_1)
        b = b - (f_b * (b - a) / (f_a - f_b))

    c = abs(b - a)
    vod.append(f"Итерация {i}: a={round(a, 3)}, b={round(b, 3)}, e={round(c, 3)}")
    tab_rows_3.append([i, round(a, 3), round(b, 3), round(c, 3)])

# Выводим результаты наших операций
for vblvod in vod:
    print(vblvod)

# Создаем таблицы и заполняем полученными данными
table_1 = PrettyTable()
table_1.field_names = ["n", "a", "b", "e"]
for row in tab_rows_1:
    table_1.add_row(row)

table_2 = PrettyTable()
table_2.field_names = ["n", "a", "b", "e"]
for row in tab_rows_2:
    table_2.add_row(row)

table_3 = PrettyTable()
table_3.field_names = ["n", "a", "b", "e"]
for row in tab_rows_3:
    table_3.add_row(row)

# Выводим таблицы
print("\nTаблица с данными для интервала (-4; -3):")
print(table_1)
print("\nТаблица с данными для интервала (0; 1):")
print(table_2)
print("\nТаблица с данными для интервала (3; 4):")
print(table_3)