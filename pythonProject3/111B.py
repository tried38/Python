def NOD(a, b):
    while a != 0 and b != 0:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a + b
def simple(a ,b):
    return NOD(a, b )==1

a = int(input("Введите число: "))
b = int(input("Введите число: "))
if simple(a ,b):
    print("Числа" , a, "и" , b ,"взаимно простые")
else:
    print("Числа", a, "и", b, " не взаимно простые")