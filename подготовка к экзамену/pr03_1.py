login='Max'
password='123456'

login_input=input('Введите логин:')
password_input=input('Введите пароль:')

if login_input!=login and password_input!=password:
    print('Доступ запрещен - логин и пароль неверные')
elif login_input!=login:
    print('Доступ запрещен - логин неверный')
elif password_input!=password:
    print('Доступ запрещен - пароль неверный')
elif login_input==login and password_input==password:
    print('Добро поаловать', login)