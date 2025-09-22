import array as a
outfile = open('lab15_4.txt', 'w')
I = a.array('f', range(0))
J = a.array('f', range(0))
IJ1 = a.array('f', range(0))
IJ2 = a.array('f', range(0))
print('1-ый массив')
for i in range(4):
    print('vvedi ', i, '-й element:', sep='', end='')
    I.append((float(input())))
print('2-ой массив')
for i in range(7):
    print('vvedi ', i, '-й element:', sep='', end='')
    J.append((float(input())))
I.append(66)
print(I)
del J[1]
print(J)
J[3] = 33
print(J)
IJ1 = I+J
print(IJ1)
IJ1_new = sorted(IJ1, reverse=True)
print(IJ1_new)
indexchisla = IJ1_new.index(33)
print('Позиция на которой оказалось число 33 - ', indexchisla)


for i in range(len(IJ1_new)):
    if i % 3 == 2:
        IJ2.append(IJ1_new[i])
print(IJ2)

prom = IJ2[-1]
for i in range(len(IJ2) - 1, 0, -1):
    IJ2[i] = IJ2[i - 1]
IJ2[0] = prom

print("Сдвиг вправо IJ2:", IJ2, file=outfile)

outfile.write('Массив I: ' + str(I))
outfile.write('\nМассив J: ' + str(J))
outfile.write('\nМассив IJ1: ' + str(IJ1))
outfile.write('\nМассив IJ1 отсортированный по убыванию: ' + str(IJ1_new))
outfile.write('\nПозиция на которой оказалось число 33 - ' + str(indexchisla))
outfile.write('\nостаток от %3==2'+str(IJ2))

