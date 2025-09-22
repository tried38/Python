def sumDigits(n):
    sum = 0
    while n != 0:
        sum += n % 10
        n = n // 10
    return sum


s = int(input("Введите число "))
n = sumDigits(s)
print(sumDigits(n))
