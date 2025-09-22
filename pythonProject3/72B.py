n = int(input("Введите натуральное число:"))
t = False
a = n % 10
n = n // 10
while n > 0:
    if a == n % 10:
        t = True
        break
    a = n % 10
    n = n // 10
if t:
    print("ДА")
else:
    print("НЕТ")
