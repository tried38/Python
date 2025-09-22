def isPrime(n):
    k = 2
    while k * k <= n and n % k != 0:
        k += 1
    return k * k > n


def giperprost(n):
    while n != 0:
        if not isPrime(n):
            return False
        n = n // 10
    return True


n = int(input("Введите число: "))

if giperprost(n):
    print("Число", n, "гиперпростое")
else:
    print("Число", n, "не гиперпростое")