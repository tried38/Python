N = int(input())
MIN = 301
f = False
for i in range(N):
    s = int(input())
    if s < MIN:
        MIN = s
    if s > 80:
        f = True
print(MIN)
if f is True:
    print("YES")
else:
    print("NO")