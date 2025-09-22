import math


def main():
    m = int(input('Введите число членов ряда: '))
    x = float(input('Введите значение x: '))

    S = 0
    for n in range(1, m+1):
        summa = math.cos(3 * n * x) / (1 + n ** 2)
        S += summa
        print('Текущий член n = ', summa, 'Сумма S =', S)

main()
