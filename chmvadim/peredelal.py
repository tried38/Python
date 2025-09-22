import math
from prettytable import PrettyTable
from sympy import integrate, Symbol, sqrt

# Исходные данные
n_1 = 3
n_2 = 6
a = 1
b = 3

# Шаг
h_1 = round((b - a) / n_1, 3)
h_2 = round((b - a) / n_2, 3)

# Функция
f_x = lambda x: math.sqrt(x - 1)

# Значения функции для n=3
x_3 = [a + i * h_1 for i in range(n_1 + 1)]
f_3 = [round(f_x(x), 4) for x in x_3]

# Создание и вывод таблицы для n=3
table_3 = PrettyTable()
table_3.field_names = ["x"] + [round(x, 3) for x in x_3]
table_3.add_row(["f(x)"] + f_3)
print('Значения для n=3, h=0.667')
print(table_3)

# Значения функции для n=6
x_6 = [a + i * h_2 for i in range(n_2 + 1)]
f_6 = [round(f_x(x), 4) for x in x_6]

# Создание и вывод таблицы для n=6
table_6 = PrettyTable()
table_6.field_names = ["x"] + [round(x, 3) for x in x_6]
table_6.add_row(["f(x)"] + f_6)
print('Значения для n=6, h=0.333')
print(table_6)

# Вычисление интеграла методом трапеций для n=3 и n=6
I_3 = round(h_1 * ((f_3[0] + f_3[-1]) / 2 + sum(f_3[1:-1])), 6)
I_6 = round(h_2 * ((f_6[0] + f_6[-1]) / 2 + sum(f_6[1:-1])), 6)

# Погрешность по Рунге
Rynge = round(abs(I_6 - I_3) / 3, 7)

# Строгая погрешность для метода трапеций (n=6)
# Вторая производная: f''(x) = -1/(4*(x-1)**(3/2))
M_2_vals = [abs(-1 / (4 * (x - 1) ** (3 / 2))) for x in x_6[1:-1]]  # Исправлено: добавлена закрывающая скобка для abs()
# Исключаем x=1, где производная не определена
M_2 = round(max(M_2_vals), 6)
V_6 = round(M_2 * ((b - a) ** 3 / (12 * n_2 ** 2)), 7)

# Метод Симпсона
I_6_C = round((h_2 / 3) * (f_6[0] + f_6[-1] + 4 * sum(f_6[1:-1:2]) + 2 * sum(f_6[2:-1:2])), 6)

# Четвертая производная: f''''(x) = 15/(16*(x-1)**(7/2))
M_4_vals = [abs(15 / (16 * (x - 1) ** (7 / 2))) for x in x_6[1:-1]]  # Исправлено: добавлена закрывающая скобка для abs()
# Исключаем x=1
M_4 = round(max(M_4_vals), 6)
V_6_C = round(M_4 * ((b - a) ** 5 / (180 * n_2 ** 4)), 7)

# Формула Ньютона-Лейбница
x = Symbol("x")
integral = integrate(sqrt(x - 1), (x, a, b))
I_nl = round(integral.evalf(), 6)

# Вывод результатов
print("Ответ:")
print(f"Формула Ньютона-Лейбница: {I_nl}")
print(f"Формула Симпсона: {I_6_C}; Строгая погрешность: {V_6_C}")
print(f"Формула трапеции (n=6): {I_6}; Строгая погрешность: {V_6}")
print(f"|I_n - I_2n| = {Rynge}")
print(f"Формула трапеции (n=3): {I_3}")