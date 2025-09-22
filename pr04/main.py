from prettytable import PrettyTable
from sympy import log
import matplotlib.pyplot as plt
import numpy as np
# Определение функции ln(1+x)
def f1(x):
    return log(1 + x)
# Функция для поиска корня уравнения ln(1+x) - (2 - x) = 0
def MyFunction(x):
    return x + log(1 + x) - 2
# Ввод границ интервала
intervA = float(input("Введите интервал 1: "))  # Начальное значение x(0)
intervB = float(input("Введите интервал 2: "))  # Второе значение (не используется в итерациях)
# Сужение интервала методом половинного деления
def metod(intervlA, intervlB):
    for _ in range(3):
        C = (intervlA + intervlB) / 2
        F = MyFunction(C)
        if F < 0:
            intervlA = C
        else:
            intervlB = C
    return intervlA, intervlB
# Сужение интервала
intervA, intervB = metod(intervA, intervB)
print(f"Суженный интервал: [{intervA}, {intervB}]")
# Инициализация таблицы
Tablica = PrettyTable()
Tablica.field_names = ["n", "x(n)", "ln(1 + x)", "2 - ln(1 + x)", "x(n) - x(n-1)"]
# Начальное значение
x_prev = intervA  # x(0)
x_current = 2 - float(f1(x_prev))  # x(1) = 2 - ln(1 + x(0))
# Добавляем первую строку в таблицу (n = 0)
Tablica.add_row([0, round(x_prev, 5), round(float(f1(x_prev)), 5), round(2 - float(f1(x_prev)), 5), "-"])
# Добавляем вторую строку в таблицу (n = 1)
difference = x_current - x_prev  # Разница между x(1) и x(0)
Tablica.add_row([1, round(x_current, 5), round(float(f1(x_current)), 5), round(2 - float(f1(x_current)), 5), round(difference, 5)])
# Метод простой итерации
tolerance = 1e-5  # Точность
max_iterations = 100  # Максимальное количество итераций
for n in range(2, max_iterations + 1):
    x_next = 2 - float(f1(x_current))  # x(n+1) = 2 - ln(1 + x(n))
    difference = x_next - x_current  # Разница между x(n+1) и x(n)
    # Добавляем строку в таблицу
    Tablica.add_row([n, round(x_next, 5), round(float(f1(x_next)), 5), round(2 - float(f1(x_next)), 5), round(difference, 5)])
    # Проверка на достижение точности
    if abs(difference) < tolerance:
        break
    # Обновляем значения для следующей итерации
    x_prev = x_current
    x_current = x_next
# Вывод таблицы
print(Tablica)
print(f"Найденный корень: {round(x_next, 5)}")
# График с пересечением
# Определение функций
def f_1(x):
    return log(1 + x)
def f_2(x):
    return 2 - x
# Определение интервала
a = -0.99  # Ограничение для log(1 + x)
b = 3
n = 1000
# Формирование списков x
x_list = np.linspace(a, b, n)
# Формирование списков f(x) для каждой функции
f_list_1 = [float(f_1(x)) for x in x_list]
f_list_2 = [float(f_2(x)) for x in x_list]
# Построение графиков
plt.plot(x_list, f_list_1, label='f(x) = ln(1 + x)', color='green', linewidth=2)
plt.plot(x_list, f_list_2, label='f(x) = 2 - x', color='blue', linewidth=2)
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