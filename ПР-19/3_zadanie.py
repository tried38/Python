#функции
def privetstvie(hello):
    print('Здраствуйте', name, 'здесь будет небольшая программа калькулятор\n')
def umnijenie(a, b):
    return a * b

#оснвной код
name = input("Ваше имя:")
privetstvie(name)
a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
if a==0 or b==0:
    print('умножение на ноль всегда дает 0')
else:
    result = umnijenie(a, b)
print('Умножение,',a, 'и',b,  '=', result,'\n')
print("Спасибо, что использовали программу!")
