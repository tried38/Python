s=int(input())
N=0
Sum=0
t=False
while s!=0:
    if s % 8 == 0:
        Sum+=s
        N+=1
        t=True
    s = int(input())
if t is True:
    print(round(Sum / N, 1))
else:
    print("NO")
