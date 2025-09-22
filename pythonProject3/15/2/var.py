s=int(input())
Sum=0
count=0
t=False
while s!=0:
    if 99<s<1000:
        Sum+=s
        count+=1
        t=True
    s = int(input())
if t is True:
    print(Sum//count)
else:
    print("NO")