import math
def calculate_f(x, z, y):
    a = 4 * x + (math.pi / math.sqrt(3))
    cosinus = abs(math.cos(a))
    b = math.sqrt(1 + cosinus)
    try:
        c = z - (1 / (z + (x / y)))
    except ZeroDivisionError:
        c = None
    if c is not None:
        first_chast = abs((y - b) * c)
    else:
        first_chast = 0
    second_chast = math.sin(math.cos(pow(math.sqrt((z + 1) ** 2), 1 / 3)))
    f_x_y_z = first_chast - second_chast
    return f_x_y_z
x1 = 4.5
z1 = 4
y1 = math.sqrt(math.pi)
result1 = calculate_f(x1, z1, y1)
print(result1)

x2 = 1
z2 = 5
y2 = 0
result2 = calculate_f(x2, z2, y2)
print(result2)