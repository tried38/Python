#Практическая работа №2
#Метод половинного деления
#Задание. Определите корни данного уравнения и уничтожте их методом
#половинного деления с точностью до Е = 0,5*10-4
#Вариант 13
#Выполнил: Абрамов Виталий гр.ИС-23Б
from prettytable import PrettyTable
import numpy as np
import matplotlib.pyplot as plt
x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]
def Nm(t1, t2):
    print()
    f1 = np.log(t1 + 2) - t1
    f2 = np.log(t2 + 2) - t2
    i = 0
    d = 1
    while d > 0.001:
        i += 1
        if f1 > 0 and f2 < 0:
            c = (t1 + t2)/2
            f = np.log(c + 2) - c
            print("-" * 50)
            print("C" + f"{i}", "=", f"{c}")
            print("f" + f"({c})", "=", f"{f}")
            if t1 > t2:
                d = (t1 - t2)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, t1, t2, d])
                    t1 = c
                else:
                    x.add_row([i, t1, t2, d])
                    t2 = c
            else:
                d = (t2-t1)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, t1, t2, d])
                    t1 = c
                else:
                    x.add_row([i, t1, t2, d])
                    t2 = c
        elif f1 < 0 and f2 > 0:
            c = (t1 + t2)/2
            f = np.log(c + 2) - c
            print("-" * 50)
            print("C" + f"{i}", "=", f"{c}")
            print("f" + f"({c})", "=", f"{f}")
            if t1 > t2:
                d = (t1 - t2)/2
                print("E" + f"{i}", "-", f"{d}")
                if f > 0:
                    x.add_row([i, t1, t2, d])
                    t2 = c
                else:
                    x.add_row([i, t1, t2, d])
                    t1 = c
            else:
                d = (t2-t1)/2
                print("E" + f"{i}", "=", f"{d}")
                if f > 0:
                    x.add_row([i, t1, t2, d])
                    t2 = c
                else:
                    x.add_row([i, t1, t2, d])
                    t1 = c
        global result
        result = c
    return 50* "_"
a = float(input("Пepвaя точка: "))
b = float(input("Вторая точка: "))
print(Nm(a, b))
print(f"Корень уравнения на интервале [{a}, {b}] равен x = {result}")
print(x)
# Определение функций
def f_1(x):
    return np.log(x + 2)  # Функция логарифма
def f_2(x):
    return 2 / x  # Обратная функция для x!=0
# Определение интервала
a = -2
b = 3
n = 205
# Вычисление шага
h = (b - a) / (n - 1)
# Формирование списков x с ограничением по области определения
x_list = np.linspace(a, b, n)
x_list_f1 = x_list[x_list > -2]  # Убираем значения, которые не подходят для f_1
x_list_f2 = x_list[x_list != 0]   # Убираем ноль, чтобы не делить на него
# Формирование списков f(x) для каждой функции
f_list_1 = f_1(x_list_f1)
f_list_2 = f_2(x_list_f2)
# Построение графиков
plt.plot(x_list_f1, f_list_1, label='f(x) = log(x + 2)', color='green', linewidth=2)
plt.plot(x_list_f2, f_list_2, label='f(x) = 2/x', color='blue', linewidth=2)
# Настройка осей
plt.gca().spines['left'].set_position('zero')
plt.gca().spines['bottom'].set_position('zero')
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.legend()
plt.title('График двух функций')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.ylim(-5, 5)  # Ограничение по оси y для лучшего отображения
plt.axhline(0, color='black', linewidth=0.5, linestyle='--')  # Добавление горизонтальной оси
plt.axvline(0, color='black', linewidth=0.5, linestyle='--')  # Добавление вертикальной оси
plt.grid(True)
plt.show()