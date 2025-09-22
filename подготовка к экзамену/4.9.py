x=int(input('Введите x: '))
y=int(input('Введите y: '))
if x>0  and y>0:
    print('1-ая четверть')
elif x<0 and y>0:
    print('2-ая четверть')
elif x<0 and y<0:
    print('3-я четверть')
elif x>0 and y<0:
    print('4-ая четверть')
elif x>0 and y==0:
    print('точка лежит на оси ординант')
elif x==0 and y>0:
    print('точка лежит на оси абсцисс')
else:
    print('Точка начала координат прямоугольной системы координат')