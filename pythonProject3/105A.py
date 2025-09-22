def name(a, b, c):
    return min(a, b, c), a + b + c - min(a, b, c) - max(a, b, c), max(a, b, c)


a = int(input("Введите число"))
b = int(input("Введите число"))
c = int(input("Введите число"))
print(name(a,b,c))
