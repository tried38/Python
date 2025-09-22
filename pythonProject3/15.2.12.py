N=int(input())
MAX=0
f = False
for i in range(N):
    s = int(input())
    if s > MAX:
        MAX = s
    if s == 0:
        f = True
print(MAX)
if f is True:
    print("YES")
else:
    print("NO")