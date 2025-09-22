#Практическая работа №2
#Метод половинного деления
#Задание. Определите корни данного уравнения и уничтожте их методом
#половинного деления с точностью до Е = 0,5*10-4
#Вариант 12
#Выполнил: Абрамов Вадим гр. ИС-23Б
from math import *
from prettytable import PrettyTable
import numpy as np
from math import *
import matplotlib.pyplot as plt
x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]
def Nm(interval1, interval2):
    print()
    f1 = interval1 ** 2 - 3*sin(interval1)
    f2 = interval2 ** 2 - 3*sin(interval2)
    i = 0
    d = 1
    while d > 0.001:
        i += 1
        if f1 > 0 and f2 < 0:
            c = (interval1 + interval2)/2
            f = c ** 2 - 3*sin(c)
            print("-" * 50)
            print("C" + f"{i}", "=", f"{c}")
            print("f" + f"({c})", "=", f"{f}")
            if interval1 > interval2:
                d = (interval1 - interval2)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, round(interval1, 3), round(interval2,3), round(d, 3)])
                    interval1 = c
                else:
                    x.add_row([i, round(interval1, 3), round(interval2,3), round(d, 3)])
                    interval2 = c
            else:
                d = (interval2-interval1)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, round(interval1, 3), round(interval2,3), round(d, 3)])
                    interval1 = c
                else:
                    x.add_row([i, round(interval1, 3), round(interval2,3), round(d, 3)])
                    interval2 = c
        elif f1 < 0 and f2 > 0:
            c = (interval1 + interval2)/2
            f = c ** 2 - 3*sin(c)
            print("-" * 50)
            print("C" + f"{i}", "=", f"{c}")
            print("f" + f"({c})", "=", f"{f}")
            if interval1 > interval2:
                d = (interval1 - interval2)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, round(interval1, 3), round(interval2,3), round(d, 3)])
                    interval2 = c
                else:
                    x.add_row([i, round(interval1, 3), round(interval2,3), round(d, 3)])
                    interval1 = c
            else:
                d = (interval2-interval1)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, round(interval1, 3), round(interval2,3), round(d, 3)])
                    interval2 = c
                else:
                    x.add_row([i, round(interval1, 3), round(interval2,3), round(d, 3)])
                    interval1 = c
        global result
        result = c
    return 50* "-"
a = float(input("Начало интервала: "))
b = float(input("Конец интервала: "))
print(Nm(a, b))
print(f"Корень уравнения на интервале [{a}, {b}] равен x = {result}")
print(x)
elemX = np.arange(-6, 6, 0.01)
elemY = elemX**2
elemY1 = np.sin(elemX) * 3
loc = "right"
plt.plot(elemX, elemY, linewidth=2, color = 'red', label = "y = x ** 2")
plt.plot(elemX, elemY1, linewidth=2, color = 'blue', label = "y = 3sinx")
plt.gca().spines["left"]. set_position("zero")
plt.gca().spines["bottom"]. set_position("zero")
plt.gca().spines["top"]. set_visible(False)
plt.gca().spines["right"]. set_visible(False)
plt.legend(title="y = X**2 - 3sinx", loc = "right")
plt.show()
