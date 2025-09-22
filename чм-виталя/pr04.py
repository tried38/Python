from prettytable import PrettyTable
from sympy import log
# Определение функции ln(1+x)
def f1(x):
    return log(1 + x)
# Функция для поиска корня уравнения ln(1+x) - (2 - x) = 0
def MyFunction(x):
    return x + log(1 + x) - 2
# Ввод границ интервала
intervA = float(input("Введите интервал 1 (начальное значение x(0)): "))  # Начальное значение x(0)
intervB = float(input("Введите интервал 2: "))  # Второе значение (не используется в итерациях)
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
max_iterations = 11  # Максимальное количество итераций
for n in range(2, max_iterations+1):
    x_next = 2 - float(f1(x_current))  # x(n+1) = 2 - ln(1 + x(n))
    difference = x_next - x_current  # Разница между x(n+1) и x(n)
    Tablica.add_row([n, round(x_next, 5), round(float(f1(x_next)), 5), round(2 - float(f1(x_next)), 5), abs(round(difference, 5))])
    if abs(difference) < tolerance:
        break
    x_prev = x_current
    x_current = x_next
print(Tablica)
print(f"Найденный корень: {round(x_next, 5)}")