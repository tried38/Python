def NOD(a, b):
    while a != 0 and b != 0:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a + b


def NOK(a, b):
    return a // NOD(a, b) * b


a = int(input("Введите числитель"))
b = int(input("Введите знаменатель"))
print("НОД(", a, ",", b, ")=", NOD(a, b))
print("НОК(", a, ",", b, ")=", NOK(a, b))