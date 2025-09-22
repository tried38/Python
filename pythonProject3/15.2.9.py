Sum = 0
count = 0
s = int(input())
while s != 0:
    count += 1
    if s % 2 == 0 and 0 < s <= 256:
        Sum += s
    s = int(input())
print(count)
print(Sum)