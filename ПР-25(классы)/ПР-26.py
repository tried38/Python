class SportCar: #Создаем класс со следующими свойствами
    mark = '' #марка автомобиля (строка)
    model = '' #модель автомобиля (строка)
    engine_power = 0 #мощность двигателя (целое число)
    max_speed = 0 #максимальная скорость (целое число

#создаем список для след. машин
cars = []
for _ in range(3):  #создаем цикл чтобы указать соответствующие свойства
    car = SportCar()
    car.mark = input('input brand:')
    car.model = input('input model:')
    car.engine_power = int(input('input engine_power(in horse power):'))
    car.max_speed= int(input('input max_speed:'))
    cars.append(car)
    print('------------')
print('Cars in vehicle fleet')
print(cars)
for car in cars: #создаем цикл для вывода на экран свойств класса
    print('Car brand',car.mark)
    print('Car model', car.model)
    print('Car engine_power', car.engine_power)
    print('Car max_speed', car.max_speed)
    print('------------')










class Hero: #Создаем класс со следующими свойствами
    def __init__(self, name, health, damage, protection):
        self.name = name #имя
        self.health = health #здоровье
        self.damage  = damage #наносимый урон
        self.protection = protection #защита
    #методы в классе Hero
    #инициализация с начальными параметрами героя и получить статус о параметрах героя
    def initialization_with_initial_parameters_and_get_status(self):
        print('Name of Hero',self.name)
        print('Health of Hero', self.health)
        print('Damage inflicted by the Hero', self.damage)
        print('Hero protection', self.protection)

    #увеличить защиту (уровень защиты игрока не может подниматься выше значения 100)
    def increase_defense(self):
        new_protection = int(self.protection * 1.5)
        if new_protection > 100:
            self.defense = 100
        else:
            self.defense = new_protection

    #нанести урон
    def deal_damage(self):
        return self.damage

    #получить урон (урон должен получаться героем, учитывая уровень защиты (формула заблокированного урона: нанесенный урон * защита / 100))
    def receive_damage(self, damage):
        blocked_damage = damage*(self.protection/100)
        true_damage = damage - blocked_damage
        self.health -= true_damage
        print(self.name, 'получил', true_damage,'урона', 'заблокировано урона', blocked_damage, 'осталось', self.health, 'hp')


hero = Hero("Олег", 60, 20, 20)
hero.initialization_with_initial_parameters_and_get_status()
hero.increase_defense()
hero.deal_damage()
hero.receive_damage(20)