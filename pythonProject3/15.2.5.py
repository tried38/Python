n=int(input())
Max=0
for i in range(n):
    s=int(input())
    if s % 10 ==3:
        Max=max(Max, s)
print(Max)