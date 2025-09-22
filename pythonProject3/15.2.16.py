N=int(input())
count=0
Sum=0
for i in range(N):
    s = int(input())
    if s > 0:
        count+=1
    Sum+=s
print(round(Sum/N,1))
if count < 5:
    print("NO")
else:
    print("YES")


