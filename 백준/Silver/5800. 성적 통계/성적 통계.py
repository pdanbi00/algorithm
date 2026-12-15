N = int(input())
for i in range(1, N+1):
    arr = list(map(int, input().split()))
    M = arr[0]
    scores = arr[1:]

    scores.sort()
    max_gap = 0
    for j in range(M-1):
        tmp = scores[j+1] - scores[j]
        max_gap = max(max_gap, tmp)

    print(f'Class {i}')
    print(f'Max {scores[M-1]}, Min {scores[0]}, Largest gap {max_gap}')