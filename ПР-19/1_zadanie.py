# Способ 1: импорт всего модуля
import car
car.carmake_car('VAZ', '2114', color='green', tow_package=True)

# Способ 2: импорт функции напрямую
from car import carmake_car
carmake_car('Toyota', 'Camry', color='black', sunroof=True)

# Способ 3: импорт функции с псевдонимом
from car import carmake_car as create_car
create_car('Ford', 'Mustang', color='red', convertible=True)

# Способ 4: импорт модуля с псевдонимом
import car as carcre
carcre.carmake_car('Mercedes', 'Benz', color='white', heated_seats=True)

# Способ 5: импорт всех функций из модуля
from car import *
carmake_car('Honda', 'Civic', color='blue', navigation=True)