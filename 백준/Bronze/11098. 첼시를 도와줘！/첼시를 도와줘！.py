T = int(input())

for _ in range(T):
    p = int(input())
    max_v = 0
    player = ''

    for _ in range(p):
        cost, name = input().split()
        if int(cost) > max_v:
            max_v = int(cost)
            player = name

    print(player)