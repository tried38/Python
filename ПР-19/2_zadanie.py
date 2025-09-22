#Zadanie 2.1
def sandwich(*ingridienti):
    print('Компоненты сэндвича:\n')
    for ingridient in ingridienti:
        print('- '+ingridient)
sandwich('сыр', 'колбаса', 'майонез\n')
sandwich('Батон','Колбаса ','Помидор ','Сыр ','Майонез ','Огурчики\n',)
sandwich('Тостовый белый хлеб','Плавленый сыр чеддер', 'Сливочное масло', 'Сыр гауда\n')

#Zadanie 2.2
def build_profile(name, familia, **user_info):
    profile = {}
    profile['имя'] = name
    profile['фамилия'] = familia
    for key, value in user_info.items():
        profile[key] = value
    return profile
my_profile = build_profile('Владимир', 'Лобухин', age=22, city='Москва', hobby='программирование')
print(my_profile)

#Zadanie 2.3
def carmake_car(make, model, **car_info):
    car = {}
    car['make'] = make
    car['model'] = model
    for key, value in car_info.items():
        car[key] = value
    return car
my_car = carmake_car('VAZ', '2114', color='green', tow_package=True)
print(my_car)