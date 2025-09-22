#Добавляем библиотеки
from prettytable import PrettyTable
import matplotlib.pyplot as plt
import numpy as np
#Вводим наше уравнение
y_dif = lambda x, y: x**2 + y**2
#Вводим начальные значения
x0 = 0; y0 = 0; h = 0.1; h2 = 0.05
#Шаг 1
#Формула Эйлера
x1 = x0 + h
y1 = round(y0 + h * (x0**2 + y0**2), 3)
#Формула Рунге
x1_2 = x0 + h2
y1_2 = y0 + h2 * (x0**2 + y0**2)
y1_zvezda = round(y0 + h * (x1_2**2 + y1_2**2), 5)
eps1 = round(abs(y1_zvezda - y1), 5)
#Шаг 2
#Формула Эйлера
x2 = round(x1 + h, 1)
y2 = round(y1 + h * (x1**2 + y1**2), 3)
#Формула Рунге
x3_2 = x1 + h2
y3_2 = y1 + h2 * (x1**2 + y1**2)
y2_zvezda = round(y1 + h * (x3_2**2 + y3_2**2), 5)
eps2 = round(abs(y2_zvezda - y2), 5)
#Шаг 3
#Формула Эйлера
x3 = round(x2 + h, 1)
y3 = round(y2 + h * (x2**2 + y2**2), 3)
#Формула Рунге
x5_2 = x2 + h2
y5_2 = y2 + h2 * (x2**2 + y2**2)
y3_zvezda = round(y2 + h * (x5_2**2 + y5_2**2), 3)
eps3 = round(abs(y3_zvezda - y3), 3)
#Шаг 4
#Формула Эйлера
x4 = round(x3 + h, 1)
y4 = round(y3 + h * (x3**2 + y3**2), 3)
#Формула Рунге
x7_2 = x3 + h2
y7_2 = y3 + h2 * (x3**2 + y3**2)
y4_zvezda = round(y3 + h * (x7_2**2 + y7_2**2), 3)
eps4 = round(abs(y4_zvezda - y4), 3)
#Шаг 5
#Формула Эйлера
x5 = round(x4 + h, 1)
y5 = round(y4 + h * (x4**2 + y4**2), 3)
#Формула Рунге
x9_2 = x4 + h2
y9_2 = y4 + h2 * (x4**2 + y4**2)
y5_zvezda = round(y4 + h * (x9_2**2 + y9_2**2), 3)
eps5 = round(abs(y5_zvezda - y5), 3)
#Шаг 6
#Формула Эйлера
x6 = round(x5 + h, 1)
y6 = round(y5 + h * (x5**2 + y5**2), 3)
#Формула Рунге
x11_2 = x5 + h2
y11_2 = y5 + h2 * (x5**2 + y5**2)
y6_zvezda = round(y5 + h * (x11_2**2 + y11_2**2), 3)
eps6 = round(abs(y6_zvezda - y6), 3)
#Шаг 7
#Формула Эйлера
x7 = round(x6 + h, 1)
y7 = round(y6 + h * (x6**2 + y6**2), 3)
#Формула Рунге
x13_2 = x6 + h2
y13_2 = y6 + h2 * (x6**2 + y6**2)
y7_zvezda = round(y6 + h * (x13_2**2 + y13_2**2), 3)
eps7 = round(abs(y7_zvezda - y7), 3)
#Шаг 8
#Формула Эйлера
x8 = round(x7 + h, 1)
y8 = round(y7 + h * (x7**2 + y7**2), 3)
#Формула Рунге
x15_2 = x7 + h2
y15_2 = y7 + h2 * (x7**2 + y7**2)
y8_zvezda = round(y7 + h * (x15_2**2 + y15_2**2), 3)
eps8 = round(abs(y8_zvezda - y8), 3)
#Шаг 9
#Формула Эйлера
x9 = round(x8 + h, 1)
y9 = round(y8 + h * (x8**2 + y8**2), 3)
#Формула Рунге
x17_2 = x8 + h2
y17_2 = y8 + h2 * (x8**2 + y8**2)
y9_zvezda = round(y8 + h * (x17_2**2 + y17_2**2), 3)
eps9 = round(abs(y9_zvezda - y9), 3)
#Шаг 10
#Формула Эйлера
x10 = round(x9 + h, 1)
y10 = round(y9 + h * (x9**2 + y9**2), 3)
#Формула Рунге
x19_2 = x9 + h2
y19_2 = y9 + h2 * (x9**2 + y9**2)
y10_zvezda = round(y9 + h * (x19_2**2 + y19_2**2), 3)
eps10 = round(abs(y10_zvezda - y10), 3)
#Создаем таблицу
table = PrettyTable()
table.field_names = ["Шаг","xi", "yi*", "yi", "e"]
#Заполняем таблицу
table.add_row(["1", x1, y1_zvezda, y1, eps1])
table.add_row(["2", x2, y2_zvezda, y2, eps2])
table.add_row(["3", x3, y3_zvezda, y3, eps3])
table.add_row(["4", x4, y4_zvezda, y4, eps4])
table.add_row(["5", x5, y5_zvezda, y5, eps5])
table.add_row(["6", x6, y6_zvezda, y6, eps6])
table.add_row(["7", x7, y7_zvezda, y7, eps7])
table.add_row(["8", x8, y8_zvezda, y8, eps8])
table.add_row(["9", x9, y9_zvezda, y9, eps9])
table.add_row(["10", x10, y10_zvezda, y10, eps10])
#Выводим таблицу
print(table)
# Создаем списки для значений xi и yi
xi_values = [x1, x2, x3, x4, x5, x6, x7, x8, x9, x10]
yi_values = [y1, y2, y3, y4, y5, y6, y7, y8, y9, y10]
# Создаем график
plt.plot(xi_values, yi_values, marker='o', linestyle='-', color='b')
plt.xlabel('xi')
plt.ylabel('yi')
plt.title("График значений xi и yi в уравнении y'= x^2+y^2")
plt.grid(True)
plt.show()