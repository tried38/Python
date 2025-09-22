import math
C = 172
T = 2000
r = 45
def compute_population(t):
    arcctg = (math.pi / 2) - math.atan((T - t) / r)
    N = (C / r) * arcctg
    return N
line = input('введите список лет через пробел:')
years_str_list = line.split()
years_list = [int(year) for year in years_str_list]
population_list=[compute_population(year) for year in years_list]



print('-'*17)
for i in range(len(years_list)):
    year = years_list[i]
    population = population_list[i]
    population_in_billions = population
    print("|%5d - %6.3f миллиард(ов)|" % (year, population_in_billions))
print('-'*17)