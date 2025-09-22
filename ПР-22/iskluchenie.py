import math
x=1
z=5
y=0
a=4*x+(math.pi/math.sqrt(3))
cosinus=math.sqrt(pow(math.cos(a),2))
b=math.sqrt(1+cosinus)
try:
    c=z-(1/(z+(x/y)))
except ZeroDivisionError:
    c=None

if c is not None:
    first_chast = abs((y - b) * c)
else:
    first_chast = 0

second_chast=math.sin(math.cos(pow(math.sqrt((z+1)**2),1/3)))
f_x_y_z=first_chast-second_chast
print(f_x_y_z)