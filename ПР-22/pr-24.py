import math
x=4.5
z=4
y=math.sqrt(math.pi)
a=4*x+(math.pi/math.sqrt(3))
cosinus=math.sqrt(pow(math.cos(a),2))
b=math.sqrt(1+cosinus)
c=z-(1/(z+(x/y)))
first_chast=abs((y-b)*c)
second_chast=math.sin(math.cos(pow(math.sqrt((z+1)**2),1/3)))
f_x_y_z=first_chast-second_chast
print(f_x_y_z)