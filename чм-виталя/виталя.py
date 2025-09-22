from prettytable import PrettyTable
y = lambda x: 2*x**3 + 9*x**2 - 6
y_p1 = lambda x: 6*x**2 + 18*x
y_p2 = lambda x: 12*x + 18
def perform_iterations(iter_start, iter_end,a, b, interval_name):
    res = []
    table_rows = []
    res.append(f"\nИнтервал {interval_name}:")
    res.append(f"Начальные значения a={a}, b={b}")
    for i in range(iter_start, iter_end):
        z_a = y(a)
        z_b = y(b)
        z_b_p1 = y_p1(b)
        z_a_p1 = y_p1(a)
        x = (a + b) / 2
        z_p1 = y_p1(x)
        z_p2 = y_p2(x)
        if z_p1 * z_p2 > 0:
            a = a - (z_a * (b - a) / (z_b - z_a))
            b = b - (z_b / z_b_p1)
        else:
            a = a - (z_a / z_a_p1)
            b = b - (z_b * (b - a) / (z_b - z_a))
        c = abs(b - a)
        res.append(f"Итерация {i}: a={round(a, 3)}, b={round(b, 3)}, c={round(c, 3)}")
        table_rows.append([i, round(a, 3), round(b, 3), round(c, 3)])
        table = PrettyTable()
    table.field_names = ["Итерация", "Начало интервала", "Конец интервала", "Корень"]
    for row in table_rows:
        table.add_row(row)
    for result in res:
        print(result)
    print(f"\nТаблица для интервала {interval_name}:")
    print(table)
# Интервал (0; 1)
perform_iterations(1, 4, 0, 1, "(0; 1)")
# Интервал (-1; 0)
perform_iterations(1, 4, -1, 0, "(-1; 0)")
# Интервал (-5; -4)
perform_iterations(1, 5, -5, -4, "(-5; -4)")