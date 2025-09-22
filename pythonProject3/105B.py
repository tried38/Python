def NOD(a, b):
    while a != 0 and b != 0:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a + b


def drobi(a, b):
    nod = NOD(a, b)
    return a // nod, b // nod


a = int(input("Введите числитель"))
b = int(input("Введите знаменатель"))
a, b = drobi(a, b)
print("После сокращения: ", a, "/", b,)
