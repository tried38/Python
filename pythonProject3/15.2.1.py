n=int(input())
Sum=0
for i in range(n):
    s=int(input())
    if s % 6 ==0:
        Sum+=s
print(Sum)