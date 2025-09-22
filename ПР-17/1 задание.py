import math
def error():
    print('Ошибка значения')


k1 = int(input('Число k1: '))
k2 = int(input('Число k2: '))
for a in range(-1, 7):
    if k2 - a == 0:
        continue
    tan_value = math.tan(a ** 2)
    if tan_value == 0:
        print('Ошибка')
        continue
    log_znach = abs(1 / tan_value) - k1
    if log_znach <= 0:
        error()
        continue
    Z_a = math.log(log_znach) / (k2 - a)
    print(Z_a)
