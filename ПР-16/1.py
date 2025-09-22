magicians = ['Гарри Поттер', 'Альбус Дамболдор', 'Сириус Блэк', 'Гермитона Гренджер', 'Северус Снегг']
def show_magicians(magicians):
    for magician in magicians:
        print(magician)
show_magicians(magicians)
print()

#Великие фокусники
def make_great(magicians):
        return ['Great ' + magician for magician in magicians]
great_magicians = make_great(magicians)
print("Великие фокусники:")
show_magicians(great_magicians)