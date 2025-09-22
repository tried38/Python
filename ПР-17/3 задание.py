import math

def main():
    k = float(input("Введите значение k: "))
    F = vvod_elements()
    vviod_elements(F)

    G = raschet_G(F, k)
    vviod_elements(G)

    summ_neg = sum_negativs(G)
    print("Сумма отрицательных элементов массива G:", summ_neg)

    G = rerol_chetnih(G)
    vviod_elements(G)

def vvod_elements():
    F = []
    for i in range(10):
        elements = float(input(f"Введите элемент массива F[{i}]: "))
        F.append(elements)
    return F


def vviod_elements(massiv):
    print("Элементы массива:", massiv)


def raschet_G(F, k):
    G = []
    for i in range(len(F)):
        G_i = k ** 3 + ((k * math.sin(F[i])) / math.sqrt(F[i]) + 1)
        G.append(G_i)
    return G


def sum_negativs(G):
    a=0
    for G_i in G:
        if G_i < 0:
            a+=G_i
    return a


def rerol_chetnih(G):
    for i in range(0, len(G), 2):
        G[i] = abs(G[i])
    return G

main()