import math

k1 = 1
k2 = 2

for z in range(-1,6):
    if math.sqrt(k1+z)<0: continue
    if k2*math.atan(1/10 * z)==0: continue
    y=math.sqrt(k1+z)-k2/k2*math.atan(1/10 * z)
    print("z =", "%.2f" % z, " f(x) =", "%.4f" % y)



#вариант 6 задание 2
