import math
from math import *
from prettytable import PrettyTable
x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]
def uravnenie(tochka1, tochka2):
    f1 = pow(tochka1,2) + pow(math.e,tochka1) - 2
    f2 = pow(tochka2,2) + pow(math.e,tochka2) - 2
    c = 0
    result = 0
    i = 0
    d = 0
    while d > 0.001:
        i += 1
        if f1 > 0 and f2 < 0:
            c = (tochka1 + tochka2)/2
            f = c ** 2 + pow(math.e,c) - 2
            print("-" * 50)
            print("C" + f"{i}", "=", f"{c}")
            print("f" + f"({c})", "=", f"{f}")
            if tochka1 > tochka2:
                d = (tochka1 - tochka2)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    tochka1 = c
                    x.add_row([i, tochka1, tochka2, d])
                else:
                    tochka2 = c
                    x.add_row([i, tochka1, tochka2, d])
            else:
                d = (tochka2-tochka1)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    tochka1 = c
                    x.add_row([i, tochka1, tochka2, d])
                else:
                    tochka2 = c
                    x.add_row([i, tochka1, tochka2, d])
        elif f1 < 0 and f2 > 0:
            c = (tochka1 + tochka2)/2
            f = c ** 2 + pow(math.e,c) - 2
            print("-" * 50)
            print("C" + f"{i}", "=", f"{c}")
            print("f" + f"({c})", "=", f"{f}")
            if tochka1 > tochka2:
                d = (tochka1 - tochka2)/2
                print("E" + f"{i}", "-", f"{d}")
                if f > 0:
                    tochka2 = c
                    x.add_row([i, tochka1, tochka2, d])
                else:
                    tochka1 = c
                    x.add_row([i, tochka1, tochka2, d])
            else:
                d = (tochka2-tochka1)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    tochka2 = c
                    x.add_row([i, tochka1, tochka2, d])
                else:
                    tochka1 = c
                    x.add_row([i, tochka1, tochka2, d])
        result = c
        return 50* "_"

a = float(input("Пepвaя точка: "))
b = float(input("Вторая точка: "))
print(uravnenie(a, b))
print(f"Корень уравнения на интервале [{a}, {b}] равен x = {result}")
print(x)