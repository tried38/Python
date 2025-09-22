import math
from prettytable import PrettyTable
import matplotlib.pyplot as plt
x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]
"ЗаданиеОтделите корни данного уравнения и "
"уточнить их методом половинного деления "
"с точностью до є = 0.001"
"Практическая работа №2"
"Метод половинного деления"
"Вариант 1"
"Выполнил МАЛЕТИН АЛЕКСЕЙ"
def uravnenie(a1, a2):
    result = 0
    i = 0
    d = 1
    while d > 0.001:
        i += 1
        c = (a1 + a2) / 2
        f = c ** 2 + math.e ** c - 2
        print("-" * 50)
        print(f"C{i} = {c}")
        print(f"f({c}) = {f}")
        if f > 0:
            a2 = c
        else:
            a1 = c
        d = abs(a2 - a1) / 2
        print("E" + f"{i}", "=", f"{d}")
        x.add_row([i, round(a1,3), round(a2,3), round(d,3)])
        result = c
    return result, a1, a2

a = float(input("Первая точка: "))
b = float(input("Вторая точка: "))
if a > b:
    a, b = b, a
result, a1, a2 = uravnenie(a, b)
result1 = (a1 + a2) / 2
print(f"Корень уравнения на интервале [{a}, {b}] равен x = ", result1)
print(x)

x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]
def uravnenie1(a1, a2):
    result1 = 0
    i = 0
    d = 1
    while d > 0.001:
        i += 1
        c = (a1 + a2) / 2
        f = c ** 2 + math.e ** c - 2
        print("-" * 50)
        print(f"C{i} = {c}")
        print(f"f({c}) = {f}")

        if f > 0:
            a1 = c
        else:
            a2 = c

        d = abs(a1 - a2) / 2
        print("E" + f"{i}", "=", f"{d}")
        x.add_row([i, round(a1,3), round(a2,3), round(d,3)])
        result1 = c
    return result1, a1, a2

# Ввод начальных точек для отрицательного интервала
a_neg = float(input("Первая точка для отрицательного интервала: "))
b_neg = float(input("Вторая точка для отрицательного интервала: "))
if a_neg > b_neg:
    a_neg, b_neg = b_neg, a_neg

result_negative, a1_neg, a2_neg = uravnenie1(a_neg, b_neg)
result_negative1 = (a1_neg + a2_neg) / 2
print(f"Корень уравнения на интервале [{a_neg}, {b_neg}] равен x = ", result_negative1)
print("\nТаблица для отрицательного интервала:")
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