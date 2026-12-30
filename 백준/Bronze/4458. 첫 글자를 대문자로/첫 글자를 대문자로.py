N = int(input())
for _ in range(N):
    line = input()
    front = line[0].upper() + line[1:]
    print(front)