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
#Admin_mamkin подкласс калсса User
class Admin_mamkin(User):
    #здесь атрибуты для подклассаAdmin_mamkin наследованы от класса User
    def __init__(self, first_name, last_name,vozrast,posesheni):
        super().__init__(first_name, last_name,vozrast,posesheni)
        self.privileges = ["разрешено добавлять сообщения", "разрешено удалять пользователей", "разрешено банить пользователей", "разрешено мутить пользователей"]

    #метод show_privileges() для вывода набора привилегий администратора
    def show_prvelegii(self):
        print("Все доступные привилегии администратора:\n")
        for prvelegii in self.privileges:
            print(prvelegii) #вывод привелегий


admin_user = Admin_mamkin("Леха", "Главный", "19", "100")
admin_user.describe_User()
admin_user.greet_User()
admin_user.show_prvelegii()


'''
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
'''