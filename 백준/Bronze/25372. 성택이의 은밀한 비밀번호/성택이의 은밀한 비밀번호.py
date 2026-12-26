N = int(input())
for _ in range(N):
    line = input()
    if 6 <= len(line) <= 9:
        print("yes")
    else:
        print("no")