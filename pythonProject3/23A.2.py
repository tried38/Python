from random import randint
N = 10
A = [ randint(0,5)  for x in range(N)]
B=[]
print(A)
x = int(input("Что ищем: "))
for i in range(len(A)):
    if A[i]==x:
        B.append(i)
if len(B)==0:
    print("Ничего не нашли")
else:
    print("Нашли: ",end="")
    for i in range(len(B)):
        if i==len(B)-1:
            print("A", [B[i]], "=", x, sep="", end="")
        else:
            print("A", [B[i]], "=", x, ", ", sep="", end="")

