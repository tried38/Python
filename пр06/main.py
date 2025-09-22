import numpy as np

# Исходная система уравнений в матричной форме: A * x = b
A = np.array([[10, 3, 4],
              [7, 20, 1],
              [-1, -1, 10]])
b = np.array([1, 15, 20])

# Приведение к виду x = C * x + d
def prepare_iteration_method(A, b):
    n = len(b)
    C = np.zeros((n, n))
    d = np.zeros(n)
    for i in range(n):
        d[i] = b[i] / A[i, i]
        for j in range(n):
            if i != j:
                C[i, j] = -A[i, j] / A[i, i]
    return C, d

C, d = prepare_iteration_method(A, b)

# Метод простой итерации
def simple_iteration(C, d, max_iter=5):
    n = len(d)
    x = np.zeros(n)  # Начальное приближение x^(0) = [0, 0, 0]
    history = [x.copy()]
    errors = [np.nan]  # Ошибка для k=0 не определена

    for k in range(1, max_iter + 1):
        x_new = C @ x + d
        error = np.max(np.abs(x_new - x))
        history.append(x_new.copy())
        errors.append(error)
        x = x_new.copy()

    return history, errors

# Выполняем итерации
history, errors = simple_iteration(C, d, max_iter=4)

# Вывод результатов с округлением до 3 знаков после запятой
print("k |    x1     |    x2     |    x3     |   Ошибка")
print("----------------------------------------------")
for k in range(len(history)):
    x1, x2, x3 = np.round(history[k], 3)
    err = np.round(errors[k], 3) if not np.isnan(errors[k]) else "—"
    print(f"{k} | {x1:8.3f} | {x2:8.3f} | {x3:8.3f} | {err:>8}")
