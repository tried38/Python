import math
from prettytable import PrettyTable

x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]


def uravnenie(tochka1, tochka2):
    f1 = pow(tochka1, 2) + pow(math.e, tochka1) - 2
    f2 = pow(tochka2, 2) + pow(math.e, tochka2) - 2
    c = 0
    result = 0
    i = 0
    d = abs(tochka2 - tochka1)  # Начальное значение d

    while d > 0.001:
        i += 1
        c = (tochka1 + tochka2) / 2
        f = c ** 2 + pow(math.e, c) - 2

        print("-" * 50)
        print(f"C{i} = {c}")
        print(f"f({c}) = {f}")

        # Обновляем значение d
        d = abs(tochka2 - tochka1) / 2
        print(f"E{i} = {d}")

        # Логика обновления точек
        if f1 > 0 and f < 0:
            tochka2 = c
            f2 = f
        elif f1 < 0 and f > 0:
            tochka1 = c
            f1 = f
        else:
            if f1 > 0:
                tochka2 = c
                f2 = f
            else:
                tochka1 = c
                f1 = f

        x.add_row([i, tochka1, tochka2, d])

    result = c
    return 50 * "_"


a = float(input("Первая точка: "))
b = float(input("Вторая точка: "))

# Убедимся, что a меньше b
if a > b:
    a, b = b, a

print(uravnenie(a, b))
print(f"Корень уравнения на интервале [{a}, {b}] равен x = {result}")
print(x)
