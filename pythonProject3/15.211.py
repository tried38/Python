N=int(input())
Min=30001
for i in range(N):
    s=int(input())
    if s % 2 ==0 and s < Min :
        Min=s
print(Min)