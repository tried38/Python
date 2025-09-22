s=int(input())
Sum=0
while s!=0:
    if s%8==0 and 9<s<100:
        Sum+=s
    s = int(input())
print(Sum)