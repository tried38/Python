n = int(input("Введите натуральное число:"))
t = False
a = n % 10
n = n // 10
while n > 0:
    n1 = n
    while n1 > 0:
        if a == n1 % 10:
            t = True
            break
        n1 = n1 // 10
    a = n % 10
    n = n // 10
if t:
    print("ДА")
else:
    print("НЕТ")
