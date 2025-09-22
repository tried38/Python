import math
from prettytable import PrettyTable

x = PrettyTable()
x.field_names = ["n", "An", "Bn", "En"]
print("Практическая работа №2")
print("Метод половинного деления")
print("Вариант 1")
print("Выполнил МАЛЕТИН АЛЕКСЕЙ")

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
        x.add_row([i, a1, a2, d])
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
        x.add_row([i, a1, a2, d])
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
