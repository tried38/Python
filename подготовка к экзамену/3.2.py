import math
x=int(input('Введите число: '))
y=int(input('Введите число: '))
if x>4 and 4<y<14:
    function = 6*y-math.pow(x,2)
elif x<3 and y<2:
    function = 5*x*y;
else:
    function=y+x
print(function)