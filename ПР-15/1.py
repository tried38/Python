z = int(input('vvedite z: '))
outfile = open('lab_15_1.txt', 'w')
if z < 4 or z >= 17 and z != 0:
    a = True
else:
    a = False
print(a)

outfile.write(str(a))
outfile.close()
