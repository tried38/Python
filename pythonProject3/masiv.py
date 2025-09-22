from random import randint
N = 1
A = [ randint(0,100)  for x in range(N)]
B=[]
C=[]
for i in A:
    if i<50:
        B.append(i)
    else:
        C.append(i)
print(A)
if len(B)==0:
    print("Элементов от 0 до 50 нет")
else:
    print("Ср.арифм. элементов [0,50): ",sum(B)/len(B))
if len(C)==0:
    print("Элементов от 50 до 100 нет")
else:
    print("Ср.арифм. элементов [50,100): ",sum(C)/len(C))
