A = int(input("Введите число : "))
B = int(input("Введите число : "))
for n in range(A, B):
    count = 0
    for k in range(2, n):
        if n % k == 0:
            count += 1
    if count == 0:
        print(n)
