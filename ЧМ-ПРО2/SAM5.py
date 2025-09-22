import math
from math import *
from prettytable import PrettyTable
x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]
def uravnenie(a1, a2):
    result = 0
    i = 0
    d = 0
    while d > 0.001:
        i += 1
        c = (a1 + a2) / 2
        f = c ** 2 + math.e ** c - 2
        print("-" * 50)
        print("C" + f"{i}", "=", f"{c}")
        print("f" + f"({c})", "=", f"{f}")

        if f > 0:
            a2 = c
        if f < 0:
            a1 = c

        if a1 > a2:
            d = (a1-a2)/2
            print("E" + f"{i}", "=", f"{d}")
        if a1 < a2:
            d = (a2-a1)/2
            print("E" + f"{i}", "=", f"{d}")

            x.add_row([i, a1, a2, d])
            result = c
    return result



a = float(input("Пepвaя точка: "))
b = float(input("Вторая точка: "))
print(uravnenie(a, b))
print(f"Корень уравнения на интервале [{a}, {b}] равен x = ", result)
print(x)