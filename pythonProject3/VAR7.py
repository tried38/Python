from random import randint
N = 10
A = [ randint(0,100)  for x in range(N)]
print(A)
X=int(input("введите X"))
if X in A:
  nX = A.index(X)  
  print ( "A[", nX, "]=", X, sep = "" )
else:
  print ( "Не нашли!" )
