import math
Ax=float(input("Введите Ax: "))
Ay=float(input("Введите Ay: "))
Bx=float(input("Введите Bx: "))
By=float(input("Введите By: "))
AB=math.sqrt((Bx-Ax)**2 + (By-Ay)**2)
print("Длина отрезка AB =", round(AB,3))
