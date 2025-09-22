def NOD(a, b):
    if a == 0 or b == 0:
        return a + b
    if a > b:
        return NOD(a - b, b)
    else:
        return NOD(a, b - a)


a = int(input("Введите чмсло: "))
b = int(input("Введите чмсло: "))
print("НОД","(",a,",",b,")""=",NOD(a,b))