x = int(input('vvedite x: '))
y = int(input('vvedite y: '))
if x > -1 and y < 4:
    f = pow(x,2)+5*y
elif x < -1 or 4 <= y < 10:
    f = abs(3*pow(x, 2)-5*y)
else:
    f = y

print(f)
