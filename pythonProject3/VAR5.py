s=int(input())
count=0
Sum=0
while s!=0:
    if s%2==0:
        Sum+=s
    count+=1
    s = int(input())
print(count)
print(Sum)