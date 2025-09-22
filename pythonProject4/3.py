import math

a = int(input("Задайте a:\n"))
x = -1

while x <= 5:
    if x - pow(a,2) < 3:
        y = math.pi * math.sqrt(x**2+a**3)

    else:
        y = 1 / pow (x,2) + a * x - 19
    print("{0} {1:.2f} {2} {3:.4f}" .format("x =", x, "y =", y))
    x += 0.6
#вариант 6 задание 3
