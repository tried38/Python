def NOD(a, b):
    while  a!= 0 and b != 0:
        if a > b:
            a = a % b
        else:
            b = b % a
    return(NOD(a,b))



a = int(input("Введите число "))
b = int(input("Введите число "))
print()
