cities = {"Нижний Новгород": {"country": "Россия","people": 1204985,"fact": "area = 410,68 км(кв)."},"Токио": {"country": "Япония","people": 14043239,"fact": "area = 2193,96 км(кв)."},"Кишенев": {"country": "Молдова","people": 700000,"fact": "area = 123 км(кв)."}}

for q, w in cities.items():
    print("Город:", q)
    print("Страна:", w['country'])
    print("Население", w['people'])
    print("Факт:", w['fact'])
