n = int(input("введить число: "))
for i in range(1, n+1):
    j = i
    right= ""
    while j != 1:
        j -= 1
        right += " " + str(j)

    left = right[::-1]
    d = " " * (2 *(n -i ))
    print(f"{d} {left}{i}{right} {d}")
