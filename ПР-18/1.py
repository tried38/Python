chisla = [1, 3, 5, 7, 9, 14, 21, 28, 30, 40, 49, 35, 70]
chisla = list(filter(lambda x: x % 7 == 0, chisla))
print("Только числа кратные 7:", chisla)