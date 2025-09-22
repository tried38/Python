import math
M=[1,3,5,7,9,-1,-3,-5,-7]
w=int(input("write number - "))
X=[]
for i in M:
    part1=math.pow(abs(w-i),1/3)
    part2=math.pow(math.sin(i),2)
    Xi=part1+part2
    X.append(Xi)
print(X)
minX=min(X)
count=0
for a in X:
    if a>=2:
        count+=1
print(minX)
print(count)