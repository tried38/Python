import math
from math import *
from prettytable import PrettyTable
import matplotlib.pyplot as plt
x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]
def uravnenie(a1, a2):
    f1 = a1 ** 2 + math.e ** a1 - 2
    f2 = a2 ** 2 + math.e ** a2 - 2
    i = 0
    d = abs(a2 - a1)  # Начальное значение d определяется как разница между a1 и a2
    while d > 0.001:
        i += 1
        c = (a1 + a2) / 2
        f = c ** 2 + math.e ** c - 2
        print("-" * 50)
        print(f"C{i} = {c}")
        print(f"f({c}) = {f}")
        # Вычисляем d
        d = (a2 - a1) / 2
        print(f"E{i} = {d}")
        if f1 > 0 and f < 0:
            a2 = c
            f2 = f
        elif f1 < 0 and f > 0:
            a1 = c
            f1 = f
        else:
            if (f > 0 and f1 > 0) or (f < 0 and f1 < 0):
                a1 = c
                f1 = f
            else:
                a2 = c
                f2 = f
        x.add_row([i, a1, a2, d])
    global result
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




# Определение функций
def f_1(x):
    return math.pow(math.e, x)
def f_2(x):
    return 2 - math.pow(x, 2)

# Определение интервала
a = -3
b = 3
n = 205
x_b = 0

# Вычисление шага
h = (b - a) / (n - 1)

# Формирование списков x
x_list = [a + h * i for i in range(n)]

# Формирование списков f(x) для каждой функции
f_list_1 = [f_1(x) for x in x_list]
f_list_2 = [f_2(x) for x in x_list]

# Построение графиков
line_f_1 = plt.plot(x_list, f_list_1, label='f(x) = e^x', color='green', linewidth=2)
line_f_2 = plt.plot(x_list, f_list_2, label='f(x) = 2 - x^2', color='blue', linewidth=2)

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