import math
from prettytable import PrettyTable
from sympy import integrate, Symbol, exp

# Исходные данные
a = -1
b = 2
n_1 = 3  # Количество интервалов для первого расчета
n_2 = 6  # Количество интервалов для второго расчета

# Шаг
h_1 = round((b - a) / n_1, 3)
h_2 = round((b - a) / n_2, 3)

# Функция
f_x = lambda x: math.exp(x/2)

# Значения функции для n=3
x_3 = [a + i * h_1 for i in range(n_1 + 1)]
f_3 = [round(f_x(x), 6) for x in x_3]

# Создание и вывод таблицы для n=3
table_3 = PrettyTable()
table_3.field_names = ["x"] + [round(x, 3) for x in x_3]
table_3.add_row(["f(x)"] + f_3)
print(f'Значения для n=3, h={h_1}')
print(table_3)

# Значения функции для n=6
x_6 = [a + i * h_2 for i in range(n_2 + 1)]
f_6 = [round(f_x(x), 6) for x in x_6]

# Создание и вывод таблицы для n=6
table_6 = PrettyTable()
table_6.field_names = ["x"] + [round(x, 3) for x in x_6]
table_6.add_row(["f(x)"] + f_6)
print(f'Значения для n=6, h={h_2}')
print(table_6)

# Вычисление интеграла методом трапеций для n=3 и n=6
I_3 = round(h_1 * ((f_3[0] + f_3[-1])/2 + sum(f_3[1:-1])), 6)
I_6 = round(h_2 * ((f_6[0] + f_6[-1])/2 + sum(f_6[1:-1])), 6)

# Погрешность по Рунге
Rynge = round(abs((I_3 - I_6) / 3), 8)

# Строгая погрешность для метода трапеций (n=6)
# Вторая производная: f''(x) = (1/4)*e^(x/2)
# Максимум на [-1,2] при x=2: (1/4)*e^(2/2) ≈ 0.25*2.71828 ≈ 0.67957
M_2 = round((1/4) * math.exp(2/2), 6)
V_6 = round(M_2 * ((b - a)**3 / (12 * n_2**2)), 8)

# Метод Симпсона
I_6_C = round((h_2 / 3) * (f_6[0] + f_6[-1] + 4 * sum(f_6[1:-1:2]) + 2 * sum(f_6[2:-1:2])), 6)

# Четвертая производная: f''''(x) = (1/16)*e^(x/2)
# Максимум на [-1,2] при x=2: (1/16)*e^(2/2) ≈ 0.0625*2.71828 ≈ 0.16989
M_4 = round((1/16) * math.exp(2/2), 6)
V_6_C = round(M_4 * ((b - a)**5 / (180 * n_2**4)), 8)

# Формула Ньютона-Лейбница
x = Symbol("x")
integral = integrate(exp(x/2), (x, a, b))
I_nl = round(integral.evalf(), 6)

# Вывод результатов
print("\nОтвет:")
print(f"Формула Ньютона-Лейбница: {I_nl}")
print(f"Формула трапеции (n=3): {I_3}")
print(f"Формула трапеции (n=6): {I_6}; Строгая погрешность: {V_6}")
print(f"Формула Симпсона (n=6): {I_6_C}; Строгая погрешность: {V_6_C}")
print(f"Погрешность по Рунге: {Rynge}")