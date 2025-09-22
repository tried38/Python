import numpy as np
filename = 'lab11_2.txt'
with open(filename, 'r') as file_object:
    line = file_object.readlines()
    for x in line:
        print(x)
    A = np.array([[3.3, 2.2, -10, 1.7],
                [1.8, 21.1, 1.3, -2.2],
                [-10, 1.1, 20, -4],
                [70, -1.7, -2.2, 3.3]])
    b = np.array([1.1,2,1,2.1])
    x = np.linalg.solve(A, b)



