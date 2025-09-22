import math

x=int(input('Введите число: '))
a=int(input('Введите число: '))

if x-pow(a,2)<3:
    y=math.pi*math.sqrt(x**2+a**3)
    print(y)
else:
    y=1/pow(x,2)+a*x-19
    print(y)



#вариант 6 задание 1