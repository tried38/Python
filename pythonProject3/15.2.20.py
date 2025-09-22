s=int(input())
count=0
while s != 0:
    if s %5 ==0 or s%9==0:
        count+=1
    s = int(input())
print(count)

