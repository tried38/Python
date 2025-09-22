from prettytable import PrettyTable
import matplotlib.pyplot as plt
import math
import numpy as np

# Определяем уравнение: y' = x*y+(e**x)
def f(x, y):
    return x*y + math.pow(math.exp,x)


# Начальные условия
x0 = - 1.0
y0 = 0.5
h = 0.1  # Шаг
n_steps = 10  # Количество шагов

# Списки для хранения результатов
table = PrettyTable()
table.field_names = ["Шаг", "x", "y (Эйлер)", "y* (Рунге)", "Погрешность ε"]
x_values = []
y_euler = []
y_runge = []

# Вычисление методом Эйлера и Рунге
for i in range(n_steps):
    # Метод Эйлера
    y_e = y0 + h * f(x0, y0)

    # Метод Рунге (уточнение)
    k1 = f(x0, y0)
    k2 = f(x0 + h / 2, y0 + h / 2 * k1)
    y_r = y0 + h * k2

    # Погрешность
    eps = abs(y_r - y_e)

    # Сохраняем результаты
    table.add_row([i + 1, round(x0, 1), round(y_e, 4), round(y_r, 4), round(eps, 6)])
    x_values.append(x0)
    y_euler.append(y_e)
    y_runge.append(y_r)

    # Обновляем значения для следующего шага
    y0 = y_e
    x0 = round(x0 + h, 10)  # Округление для избежания накопления ошибок

# Вывод таблицы
print("Таблица результатов для y' = x² + y, h = 0.1, x₀ = 1, y₀ = 0:")
print(table)

# Построение графика
plt.plot(x_values, y_euler, 'bo-', label="Метод Эйлера")
plt.plot(x_values, y_runge, 'r--', label="Метод Рунге")
plt.xlabel('x')
plt.ylabel('y')
plt.title("Решение y' = x² + y\nМетод Эйлера vs Рунге")
plt.legend()
plt.grid(True)
plt.show()