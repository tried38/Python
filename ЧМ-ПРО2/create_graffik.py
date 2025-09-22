import matplotlib.pyplot as plt
import math

# Определение функций
def f_1(x):
    return math.pow(math.e, x)

def f_2(x):
    return 2 - math.pow(x, 2)

# Определение интервала
a = -3
b = 3
n = 205
x_b = 0

# Вычисление шага
h = (b - a) / (n - 1)

# Формирование списков x
x_list = [a + h * i for i in range(n)]

# Формирование списков f(x) для каждой функции
f_list_1 = [f_1(x) for x in x_list]
f_list_2 = [f_2(x) for x in x_list]

# Построение графиков
line_f_1 = plt.plot(x_list, f_list_1, label='f(x) = e^x', color='green', linewidth=2)
line_f_2 = plt.plot(x_list, f_list_2, label='f(x) = 2 - x^2', color='blue', linewidth=2)

# Настройка осей
plt.gca().spines['left'].set_position('zero')
plt.gca().spines['bottom'].set_position('zero')
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

plt.legend()
plt.title('График двух функций')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.ylim(-5, 5)  # Ограничение по оси y для лучшего отображения
plt.axhline(0, color='black', linewidth=0.5, linestyle='--')  # Добавление горизонтальной оси
plt.axvline(0, color='black', linewidth=0.5, linestyle='--')  # Добавление вертикальной оси
plt.grid(True)
plt.show()











    #return f1, f2

#a = float(input("Пepвaя точка: "))
#b = float(input("Вторая точка: "))
#f1, f2 = uravnenie(a, b)
#print(uravnenie(a, b))
#print(f1)
#print(f2)