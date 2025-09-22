import numpy as np
filename = 'lab11_1.txt'
with open(filename, 'w') as file_object:
    n = int(input('Введите число строк квадратной матрицы: '))
    M = np.random.uniform(-8, 6, (n, n))
    print("Сгенерированная матрица М:\n", M)
    file_object.write("Сгенерированная матрица М:\n")
    file_object.write(str(M))
    M1 = np.round(M, 1)
    print("\nСгенерированная матрица М1:\n", M1)
    file_object.write("\nСгенерированная матрица М1:\n")
    file_object.write(str(M1))
    M[:, 1] = np.abs(M[:, 1])
    print("\nСгенерированная матрица М:\n", M)
    file_object.write("\nСгенерированная матрица М (элементы второго разряда заменены на модули):\n")
    file_object.write(str(M))
    mean_M = np.mean(M)
    print("Сред. арифм. матрицы М:\n", mean_M)
    file_object.write("\nСред. арифм. матрицы М:\n")
    file_object.write(str(mean_M))




