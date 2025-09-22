N = int(input("Введите N: "))
for i in range(1, N + 1):
    count = 0
    b = i
    while b != 0:
        count += 1
        b //= 10
    if (i ** 2) % (10 ** count) == i:
        print(i, "*", i, "=" ,i**2)
