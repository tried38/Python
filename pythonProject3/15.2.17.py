N=int(input())
a=10
count=0
t=False
for i in range(N):
    s = int(input())
    if s < 5:
        count+=1
    if s==10:
        t=True
print(count)
if t is True:
    print("YES")
else:
    print("NO")

