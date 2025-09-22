x = 10
y = 12

#истина
print((x==10) and (y==12))
print((x>4) and (y<13))
print()
#ложь
print((x!=10) and (y!=12))
print((x<=8) and (y<=10))
print()
#истина
print((y<=13) or (x==5))
print((x>=y) or (y==12))
print()
#ложь
print((y<6) or (x<=9))
print((x!=10) or (y<=4))

c=str('Python')
b=str('C#')
print()
#истина
print((c!=b) or (b=='C#'))
print((b!=c) and (c=='Python'))
print()
#ложь
print((b==c) and (c=='Java'))
print((b=='poka') or (c=='C'))