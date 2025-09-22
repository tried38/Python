from math import *
from prettytable import PrettyTable
import numpy as np
import matplotlib.pyplot as plt
x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]
def Nm(tochka1, tochka2):
    print()
    f1 = tochka1 ** 2 - 3*sin(tochka1)
    f2 = tochka2 ** 2 - 3*sin(tochka2)
    i = 0
    d = 1
    while d > 0.001:
        i += 1
        if f1 > 0 and f2 < 0:
            c = (tochka1 + tochka2)/2
            f = c ** 2 - 3*sin(c)
            print("-" * 50)
            print("C" + f"{i}", "=", f"{c}")
            print("f" + f"({c})", "=", f"{f}")
            if tochka1 > tochka2:
                d = (tochka1 - tochka2)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, tochka1, tochka2, d])
                    tochka1 = c
                else:
                    x.add_row([i, tochka1, tochka2, d])
                    tochka2 = c
            else:
                d = (tochka2-tochka1)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, tochka1, tochka2, d])
                    tochka1 = c
                else:
                    x.add_row([i, tochka1, tochka2, d])
                    tochka2 = c
        elif f1 < 0 and f2 > 0:
            c = (tochka1 + tochka2)/2
            f = c ** 2 - 3*sin(c)
            print("-" * 50)
            print("C" + f"{i}", "=", f"{c}")
            print("f" + f"({c})", "=", f"{f}")
            if tochka1 > tochka2:
                d = (tochka1 - tochka2)/2
                print("E" + f"{i}", "-", f"{d}")
                if f > 0:
                    x.add_row([i, tochka1, tochka2, d])
                    tochka2 = c
                else:
                    x.add_row([i, tochka1, tochka2, d])
                    tochka1 = c
            else:
                d = (tochka2-tochka1)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, tochka1, tochka2, d])
                    tochka2 = c
                else:
                    x.add_row([i, tochka1, tochka2, d])
                    tochka1 = c
        global result
        result = c
    return 50* "_"
a = float(input("Пepвaя точка: "))
b = float(input("Вторая точка: "))
print(Nm(a, b))
print(f"Корень уравнения на интервале [{a}, {b}] равен x = {result}")
print(x)
elemX = np.arange(-4, 4, 0.01)
elemY = elemX**2
elemY1 = np.sin(elemX) * 3
loc = "upper right"
plt.plot(elemX, elemY, linewidth=2, color = 'red', label = "y = x ** 2")
plt.plot(elemX, elemY1, linewidth=2, color = 'blue', label = "y = 3sinx")
plt.gca().spines["left"]. set_position("zero")
plt.gca().spines["bottom"]. set_position("zero")
plt.gca().spines["top"]. set_visible(False)
plt.gca().spines["right"]. set_visible(False)
plt.legend()
plt.show()