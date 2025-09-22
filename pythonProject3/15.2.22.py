s=int(input())
count=0
Sum=0
while s!=0:
    if 0<s<256 and s%2==0:
        Sum+=s
    count+=1
    s = int(input())
print(Sum)
print(count)