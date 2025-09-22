def function(a):
    a1 = a
    x = 0
    count = 0
    while a1 != 0:
        a1 = a1 // 10
        count += 1
    while count != 0:
        x += (a % 10) * 10 ** (count - 1)
        a = a // 10
        count-=1
    return(x)


a = int(input("Введите натуральное число : "))
print(function(a))
