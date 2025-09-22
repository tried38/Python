#
a = int(input('Введите число :'))
b = int(input('Введите число :'))
c = int(input('Введите число :'))
d = int(input('Введите число :'))
e = int(input('Введите число :'))
if a >= b and a >= c and a >= d and a >= e:
   print("Наибольшее число",a)
elif b > a and b > c and b > d and b > e:
   print("Наибольшее число",b)
elif c > a and c > b and c > d and c > e:
   print("Наибольшее число",c)
elif d > a and d > b and d > c and d > e:
   print("Наибольшее число",d)
elif e > a and e > b and e > c and e > d:
   print("Наибольшее число",e)

