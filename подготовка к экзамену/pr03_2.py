number_1 = int(input("Введите первое число:"))
number_2 = int(input("Введите второе число:"))
oper = input("Введите знак операции:")

if oper == "+":
    result = number_1+number_2
    print("Сумма: " + str(result))
if oper == "-":
    result = number_1-number_2
    print("Вычитание: " + str(result))
if oper == "/":
    result = number_1/number_2
    print("Разность: " + str(result))
if oper == "*":
    result = number_1*number_2
    print("Произведение: " + str(result))
if oper == "//":
    result = number_1//number_2
    print("Разность: " + str(result))
if oper == "%":
    result = number_1%number_2
    print("Остаток: " + str(result))  