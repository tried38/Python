count=0
s = int(input())
while s != 0:
    if s % 4 ==0 and 99 < s < 1000:
        count+=1
    s = int(input())
print(count)