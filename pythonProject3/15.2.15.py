Sum=0
count=0
s = int(input())
while s != 0:
    if s % 8 ==0:
        Sum+=s
        count+=1
    s=int(input())
if count == 0:
    print("NO")
else:
    print(round(Sum/count,1))