n = int(input("Введите число : "))
k = int(input("Введите число : "))
while k > 0:
    print(n // k,
          end="")
    n = n % k
    k = k // 2
