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

print('-'*67)
print('|%4s | %6s| %8s| %10s|'%('Nпп', 'x', 'y' 'z','f(x,y,z)'))
print('-'*67)
N = 20
for i in range(1, N + 1):
    x = math.cos(i * math.pi / 3)
    y = math.sin(i * math.pi / 3)
    z = i / math.e**i
    f_value = calculate_f(x, z, y)
    print('| %4s | %6.4f | %8.4f | %10.4f | %10.4f |' % (i, x, y, z, f_value))
print('-'*67)