strings = ["Первая строка", "Вторая строка", "Третья строка", "Четвертая строка"]

# Выводим строки с тире после каждой буквы
for string in strings:
    modified_string = ""
    for char in string:
        modified_string += char + "-"
    print(modified_string)