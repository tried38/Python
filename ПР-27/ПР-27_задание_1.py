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


class IceCreamStand(Restaurant):
    def __init__(self,rest_name,cus_type):
        super().__init__(rest_name,cus_type)
        self.flavors = []

    def sozdanie_ice_cream(self,flavors):
        self.flavors.append(flavors)

    def show_flavors(self):
        print("Все доступные сорта мороженного в киоске:\n")
        for flavor in self.flavors:
            print(flavor)




# Создаем экземпляр IceCreamStand
ice_cream_stand = IceCreamStand("Сладкие Угощения", "Десерты")
# Добавляем сорта мороженого
ice_cream_stand.sozdanie_ice_cream("1)Пломбир")
ice_cream_stand.sozdanie_ice_cream("2)Шоколад")
ice_cream_stand.sozdanie_ice_cream("3)Клубника")
ice_cream_stand.sozdanie_ice_cream("4)Арбуз дыня")
ice_cream_stand.sozdanie_ice_cream("5)Киви банан клубника")

# Вызываем метод для отображения
ice_cream_stand.show_flavors()


print("\n")
my_restaurant = Restaurant("Русская кухня", "Русская")
my_restaurant.describe_restaurant()
my_restaurant.open_restaurant()
print()