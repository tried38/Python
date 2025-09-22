N=int(input())
count=0
for i in range(N):
    s = int(input())
    if s % 4 ==0 and s % 7 !=0:
        count+=1
print(count)