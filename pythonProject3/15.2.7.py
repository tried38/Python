s=int(input())
Sum=0
while s !=0 :
    if s % 6 ==0 and s % 10 == 4:
        Sum+=s
    s = int(input())
print(Sum)