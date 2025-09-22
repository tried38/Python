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




