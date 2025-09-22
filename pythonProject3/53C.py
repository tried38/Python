#
a = int(input('Возраст Антона:'))
b = int(input('Возраст Бориса:'))
c = int(input('Возраст Виктора:'))
if a>b and a>c:
    print("Антон старше всех")
if b>a and b>c:
    print("Борис старше всех")
if c>a and c>b:
    print("Виктор старше всех")
if a==b>c:
    print("Антон и Бориc старше Виктора")
if a==c>b:
    print("Антон и Виктор старше Бориса")
if b==c>a:
    print("Виктор и Бориc старше Антона")
if a==b==c:
    print("Все одного возраста")
