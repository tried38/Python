#Задание про Ресторан
class Restaurant:
    #все атрубуты для класса Restaurant
    def __init__(self,rest_name,cus_type):
        self.rest_name = rest_name
        self.cus_type = cus_type
        self.number_served = 0

    # метод describe_restaurant выводит два атрибута из класса Restaurant
    def describe_restaurant(self):
        print("Ресторан:", self.rest_name)
        print("Тип кухни:", self.cus_type)

    # метод open_restaurant выводит сообщение о том что ресторан открыт
    def open_restaurant(self):
        print("Restaurant",self.rest_name,"open!")

    # метод set_number_served показывает кол-во обслуженных посетителей
    def set_number_served(self, number):
        self.number_served = number

    # метод increment_number_served увеличивает кол-во обслуженных посетителей на заданную велечину
    def increment_number_served(self, increment):
        self.number_served += increment


my_restaurant = Restaurant("Русская кухня", "Русская")
my_restaurant.describe_restaurant()
my_restaurant.open_restaurant()
print()
my_restaurant1 = Restaurant("Французская кухня", "Франция")
my_restaurant1.describe_restaurant()
my_restaurant1.open_restaurant()
print()
my_restaurant2 = Restaurant("Итальянская кухня", "Италия")
my_restaurant2.describe_restaurant()
my_restaurant2.open_restaurant()

restaurant = Restaurant("Русская кухня", "Русская")
print("Количество обслуженных посетителей:", restaurant.number_served)
restaurant.set_number_served(10)
print("Количество обслуженных посетителей после изменения:", restaurant.number_served)
restaurant.increment_number_served(5)
print("Количество обслуженных посетителей после увеличения:", restaurant.number_served)

#Задание про Пользователя
class User:
    #класс User со всеми атрибутами и методами из подзаданий
    def __init__(self, first_name, last_name,vozrast,posesheni):
        self.first_name = first_name
        self.last_name = last_name
        self.vozrast = vozrast
        self.posesheni = posesheni
        self.login_attempts = 0 #атрибут - попытки входа(изначальный)
    #метод describe_User выводит сводку с информацией о пользователе
    def describe_User(self):
        print("Name:", self.first_name)
        print("Last name:", self.last_name)
        print("Age:", self.vozrast)
        print("quantity posesheni:", self.posesheni)

    # метод greet_User выводит персональное приветствие для пользователя
    def greet_User(self):
        print("Hello",self.first_name,"glad to see you")

    # метод increment_login_attempts увеличивающий значение login_attempts на 1
    def increment_login_attempts(self):
        self.login_attempts += 1

    # метод reset_login_attempts обнуляющий значение login_attempts
    def reset_login_attempts(self):
        self.login_attempts = 0


print()
User_1 = User("Андерй", "Андронов", "25", "10")
User_1.describe_User()
User_1.greet_User()
print()
User_2 = User("Олег", "Антипов", "27", "15")
User_2.describe_User()
User_2.greet_User()
print()
for _ in range(7):
    User_1.increment_login_attempts()
for _ in range(5):
    User_2.increment_login_attempts()

print("Количество попыток входа:", User_1.login_attempts)
print("Количество попыток входа:", User_2.login_attempts)

User_1.reset_login_attempts()
User_2.reset_login_attempts()
print("Количество попыток входа после обнуления у User_1:", User_1.login_attempts)
print("Количество попыток входа после обнуления у User_2:", User_2.login_attempts)