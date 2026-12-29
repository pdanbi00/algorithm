T = int(input())
for _ in range(T):
    idx, line = input().split()
    idx = int(idx)
    tmp = line[:idx-1] + line[idx:]
    print(tmp)