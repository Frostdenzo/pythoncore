sum1 = 0
sum2 = 0
a= int(input("введіть номер білету: "))

if len(a)!=6 and a.isdigit():
    print("помилка")
    exit(0)

b = 0
for n in a:
    b += 1
    if b <= 3:





