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