x=int(input('Введите число: '))
y=int(input('Введите число: '))
if x>5 and 4<y<5:
    function=6*x+2*y
elif 0<x<=5 and y<=4:
    function=3-x*y
else:
    function=y+x
print(function)