import matplotlib.pyplot as plt
import numpy as np
from prettytable import PrettyTable
from math import sin, asin

# Функция для поиска корня уравнения sin(x) - 0.2x + 0.5 = 0
def MyFunction(x):
    return sin(x) - 0.2 * x + 0.5

# Метод половинного деления
def bisection_method(a, b, iterations=2):
    for _ in range(iterations):
        c = (a + b) / 2
        if MyFunction(a) * MyFunction(c) < 0:
            b = c  # Корень находится между a и c
        else:
            a = c  # Корень находится между c и b
    return a, b

# Метод простой итерации
def simple_iteration(initial_x, tolerance=1e-5, max_iterations=100):
    x_current = initial_x
    table = PrettyTable()
    table.field_names = ["n", "x(n)", "sin(x)", "0.2x - 0.5", "x(n) - x(n-1)"]

    # Добавляем первую строку (n = 0)
    table.add_row([0, round(x_current, 5), round(sin(x_current), 5), round(0.2 * x_current - 0.5, 5), "-"])

    for n in range(1, max_iterations + 1):
        # Вычисляем новое значение x
        arg = 0.2 * x_current - 0.5
        if arg < -1 or arg > 1:
            print("Ошибка: аргумент arcsin выходит за пределы [-1, 1].")
            break

        x_next = asin(arg)
        difference = x_next - x_current

        # Добавляем строку в таблицу
        table.add_row([n, round(x_next, 5), round(sin(x_next), 5), round(0.2 * x_next - 0.5, 5), round(difference, 5)])

        # Проверка на достижение точности
        if abs(difference) < tolerance:
            break

        # Обновляем значение для следующей итерации
        x_current = x_next

    return table, x_next

# Ввод интервала
intervA = -1.57
intervB = 0.0

# Построение графика
def plot_graph(interval):
    x_values = np.linspace(interval[0], interval[1], 500)
    y1_values = np.sin(x_values) + 0.5  # y = sin(x) + 0.5
    y2_values = 0.2 * x_values  # y = 0.2x

    plt.plot(x_values, y1_values, label="y = sin(x) + 0.5", color="blue")
    plt.plot(x_values, y2_values, label="y = 0.2x", color="red")
    plt.axhline(0, color="black", linewidth=0.5, linestyle="--")  # Ось X
    plt.axvline(0, color="black", linewidth=0.5, linestyle="--")  # Ось Y
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("График: sin(x) - 0.2x + 0.5 = 0")
    plt.legend()
    plt.grid()
    plt.show()

# Построение графика
plot_graph([intervA, intervB])

# Метод половинного деления для сужения интервала
intervA, intervB = bisection_method(intervA, intervB)
print(f"Суженный интервал: [{intervA}, {intervB}]")

# Начальное значение для метода простой итерации
initial_x = -0.785  # Задаем начальное значение x(0) = -0.785

# Выполнение метода простой итерации и вывод таблицы
result_table, root = simple_iteration(initial_x)
print(result_table)
print(f"Найденный корень: {round(root, 5)}")