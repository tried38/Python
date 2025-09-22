def stepen_chisla(base, exp):
    if exp == 1:
        return base
    else:
        return base * stepen_chisla(base, exp - 1)
num = int(input('Введите число: '))
stepen = int(input('Введите степень: '))
result = stepen_chisla(num, stepen)
print(num, 'в степени', stepen, '=', result)



stepen_chisla_lambda = lambda base, exp: base if exp == 1 else base * stepen_chisla_lambda(base, exp - 1)
number = int(input("Введите число: "))
stepen_1 = int(input("Введите степень: "))
result_lambda = stepen_chisla_lambda(num, stepen_1)
print(num, 'в степени', stepen_1 , '=', result_lambda)