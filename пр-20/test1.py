line = input('введите список лет через пробел:')
years_str_list = line.split()
n = len(years_str_list)
years_list = []
for n in years_str_list:
    years_list.append(int(n))
print(years_list)