from prettytable import PrettyTable
import matplotlib.pyplot as plt
import math
print("Практическая работа №12 Вариант 7")
# Определяем уравнение: v' = x*v + e^x
def f(x, v):
    return x * v + math.exp(x)
# Начальные условия
x0 = -1.0
v0 = 0.5
h = 0.1  # Шаг
h2 = h / 2  # Половина шага
n_steps = 10  # Количество шагов (от -1 до 0 с шагом 0.1)
# Создаем таблицу
table = PrettyTable()
table.field_names = ["Шаг", "xi", "yi*", "yi", "e"]
# Списки для хранения значений
xi_values = []
yi_values = []  # Только значения метода Эйлера
# Вычисляем решение для каждого шага
for i in range(1, n_steps + 1):
    # Метод Эйлера
    xi = round(x0 + h, 1)
    yi = round(v0 + h * f(x0, v0), 4)
    # Метод Рунге (с половинным шагом) - только для таблицы
    x_half = x0 + h2
    v_half = v0 + h2 * f(x0, v0)
    yi_star = round(v0 + h * f(x_half, v_half), 4)
    # Погрешность
    epsilon = round(abs(yi_star - yi), 4)
    # Добавляем данные в таблицу
    table.add_row([i, xi, yi_star, yi, epsilon])
    # Сохраняем значения для графика (только метод Эйлера)
    xi_values.append(xi)
    yi_values.append(yi)
    # Обновляем значения для следующего шага
    x0 = xi
    v0 = yi
# Выводим таблицу
print("Таблица результатов для y' = x*y + e^x, h = 0.1, x₀ = -1, y₀ = 0.5:")
print(table)
# Строим график только метода Эйлера
plt.plot(xi_values, yi_values, 'bo-', label="Метод Эйлера")
plt.xlabel('x')
plt.ylabel('y')
plt.title("Решение y' = x*y + e^x\nМетод Эйлера")
plt.legend()
plt.grid(True)
plt.show()
