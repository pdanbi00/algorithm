N, M = map(int, input().split())
for _ in range(N):
    line = input()
    tmp = line[::-1]
    print(''.join(tmp))