import math
pi_const = round(math.pi, 2)
def obiem_konusa(height, radius):
    V = (height * pi_const * (radius ** 2)) / 3
    return V

height = 10
radius = 5
print("Объем конуса (обычная функция):", obiem_konusa(height, radius))


obiem_konusa = lambda height, radius: (height * pi_const * (radius ** 2)) / 3
print("Объем конуса (анонимная функция):", obiem_konusa(height, radius))