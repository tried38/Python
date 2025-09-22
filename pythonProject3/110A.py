def perfect(a):
    count=0
    for i in range(1 ,a):
        if a % i == 0:
            count+=i

    return a == count






a = int(input("Введите натуральное число:"))
if perfect(a):
    print("Число" , a , "совершенное")
else:
    print("Число", a, " не совершенное")