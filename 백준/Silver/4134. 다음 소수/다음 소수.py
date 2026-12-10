import math
def func(n):
    if n <= 1:
        return 2
    while True:
        possible = True
        for i in range(2, int(math.sqrt(n)) + 1):
            if n % i == 0:
                n += 1
                possible = False
                break
        if possible:
            return n

T = int(input())

for _ in range(T):
    num = int(input())

    print(func(num))