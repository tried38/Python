print(" Практическая работа 03")
print(" Комбинированный метод хорд и касательных")
print(" Вариант 8")
print(" Выполнил: Малетин Алексей ")
print(" ИС-23Б")
print(" Отделите аналитически один из корней доанного уравнения и определите его точностью до ε=0.001 комбенированным методом хорд и касательных.")
print()
print("f(x) = x^3 - 12x + 6")

# Определяем функцию
def f(x):
    return x ** 3 -12 * x + 6
# Вычисляем первую производную f'(x)
def f_pervaia_proizvd(x):
    return 3 * x ** 2  - 12
# Вычисляем вторую производную f''(x)
def f_vtoraia_proizvd(x):
    return 6 * x
# Метод для уточнения интервала
def refine_interval(a0, b0, func, f_prime, f_double_prime, epsilon=0.001):
    results = []
    iteration = 1
    m = 0
    # Определяем знак на первом шаге
    mid = (a0 + b0) / 2
    fp_mid = f_prime(mid)
    fpp_mid = f_double_prime(mid)
    znak = fp_mid * fpp_mid
    # Выводим информацию о знаке
    if znak > 0:
        print()
        print(f"Используем формулы для sign > 0.")
    else:
        print()
        print(f"Используем формулы для sign < 0.")
    while True:
        if znak > 0:
            # Формулы для znak > 0
            a1 = a0 - (func(a0) * (b0 - a0)) / (func(b0) - func(a0))
            b1 = b0 - (func(b0) / f_prime(b0))
            # Вывод шагов
            print(f"\nШаг {iteration} (sign > 0):")
            print(f"a{iteration} = a{m} - (f(a{m}) * (b{m} - a{m})) / (f(b{m}) - f(a{m})) = {a0:.3f} - ({func(a0):.3f} * ({b0:.3f} - {a0:.3f})) / ({func(b0):.3f} - {func(a0):.3f}) = {a1:.3f}")
            print(f"b{iteration} = b{m} - f(b{m}) / f'(b{m}) = {b0:.3f} - {func(b0):.3f} / {f_prime(b0):.3f} = {b1:.3f}")
        else:
            # Формулы для znak < 0
            a1 = a0 - (func(a0) / f_prime(a0))
            b1 = b0 - (func(b0) * (b0 - a0)) / (func(b0) - func(a0))
            # Вывод шагов
            print(f"\nШаг {iteration} (sign < 0):")
            print(f"a{iteration} = a{m} - f(a{m}) / f'(a{m}) = {a0:.3f} - ({func(a0):.3f} / {f_prime(a0):.3f}) = {a1:.3f}")
            print(f"b{iteration} = b{m} - f(b{m}) * (b{m} - a{m})) / (f(b{m}) - f(a{m})) = {b0:.3f} - {func(b0):.3f} * ({b0:.3f} - {a0:.3f})) / ({func(b0):.3f} - {func(a0):.3f}) = {b1:.3f}")
        # Вычисляем e
        e = abs(a1 - b1)
        results.append([iteration, a0, b0, e])  # Добавляем номер итерации в таблицу
        # Вывод e
        print(f"e = |a{iteration} - b{iteration}| = |{a1:.3f} - {b1:.3f}| = {e:.5f}")
        # Проверяем точность
        if e <= epsilon:
            break
        # Обновляем интервал
        a0, b0 = a1, b1
        iteration += 1
        m += 1
    # Вычисляем корень
    root = (a0 + b0) / 2
    print(f"\nКорень данного интервала равен: {root:.3f}")
    return results
# Основной алгоритм
def main():
    # Фиксированные интервалы
    intervals = [(-4, -3), (-1, 0), (3, 4)]
    print("Фиксированные интервалы:", intervals)
    # Обрабатываем каждый интервал
    for i, (a0, b0) in enumerate(intervals):
        print(f"\nОбработка интервала {i + 1}: [{a0}, {b0}]")
        results = refine_interval(a0, b0, f, f_pervaia_proizvd, f_vtoraia_proizvd)
        # Выводим таблицу
        headers = ["n", "aₙ", "bₙ", "e"]
        print("\nТаблица результатов:")
        print("|".join(header.center(15) for header in headers))
        print("-" * 60)
        for row in results:
            print("|".join(f"{val:.5f}".center(15) for val in row))

# Запуск программы
if __name__ == "__main__":
    main()