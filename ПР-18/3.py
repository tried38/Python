import math
pi_const = round(math.pi, 2)
a = lambda r: pi_const * (r ** 2)
r = 5
print('Площадь с радиусом', r, '=', a(r))