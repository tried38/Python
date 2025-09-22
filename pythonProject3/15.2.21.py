s=int(input())
Sum=0
Razn=0
Chet=0
NeChet=0
while s!=0:
    if s>0:
        Chet+=1
    if s<0:
        NeChet+=1
    Sum+=s
    s = int(input())
Razn=Chet-NeChet
print(Sum)
print(Razn)