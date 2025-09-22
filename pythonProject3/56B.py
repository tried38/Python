a = int(input("Введите возраст"))
if a==1 or a==21 or a==31 or a==41 or a==51:
    print("Вам", a, "год" )
elif a>=2 and a<5 or a>=22 and a<=24 or a>=32 and a<=34 or a>=42 and a<=44 or a>=52 and a<= 54:
    print("Вам", a, "года" )
elif a>=5 and a<=20 or a>=25 and a<=30 or a>=35 and a<=40 or a>=45 and a<=50 or a>=55 and a<=60:
    print("Вам", a, "лет")
elif a>60 or a<=0:
    print("Некоректный возраст")
