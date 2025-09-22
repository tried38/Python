import random
guess_1=random.randint(1,10)
guess=int(input('Введите число:'))

if guess==guess_1:
    print("Вы угадали :)")
elif guess>guess_1:
    print("Вы не угадали :( , загаданное число меньше")
elif guess<guess_1:
    print("Вы не угадали :( , загаданное число больше")