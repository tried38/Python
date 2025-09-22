n=int(input())
Max=0
for i in range(n):
    s=int(input())
    if s % 5 ==0:
        Max=max(Max, s)
print(Max)