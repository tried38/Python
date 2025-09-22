N=int(input())
a=[]
for i in range(N):
    s=int(input())
    if s%4==0:
        a.append(s)
print(max(a))
