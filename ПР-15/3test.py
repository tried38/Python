import math
import array as a
B = a.array('f', range(10))
b = int(input('vvedite b: '))
A = a.array('f', range(0))
for i in range(10):
    print('vvedi ', i, '-й element:', sep='', end='')
    A.append(float(input()))

for i in range(10):
    B[i] = pow(b + A[i], 1/3) - pow(math.tan(A[i]), 2)
    print(i, '-ый element v massive', B[i])
print('min element v massive B', min(B))

min_znach = B.index(min(B))
a=B[min_znach]
B.pop(min_znach)
B.append(a)
for i in range(10):
    print(B[i])