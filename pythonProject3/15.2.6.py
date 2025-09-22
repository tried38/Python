n=int(input())
Min=30001
for i in range(n):
    s=int(input())
    if s % 10 ==6:
        Min=min(Min, s)
print(Min)