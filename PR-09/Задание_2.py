technical_school = {"ИС-23А": 25, "ИС-23Б": 30,"ИС-22А": 28,"ИС-22Б": 27,"ИС-21А": 26}
#2
a = "ИС-22А"
students_in_group = technical_school.get(a)
print("Количество студентов в группе:", students_in_group)
#3.1
technical_school["ИС-22А"]=26
#3.2
technical_school["ИС-24А"] = 24
technical_school["ИС-24Б"] = 23
#3.3
del technical_school["ИС-22Б"]

print(technical_school)