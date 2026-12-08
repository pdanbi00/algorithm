import sys

input = sys.stdin.readline

N, B, C = map(int, input().split())
A = list(map(int, input().split())) + [0, 0]

if B < C:
    C = B

cost = 0

for i in range(N):
    if A[i + 1] > A[i + 2]:
        k = min(A[i], A[i + 1] - A[i + 2])
        A[i] -= k
        A[i + 1] -= k
        cost += (B + C) * k

    k3 = min(A[i], A[i + 1], A[i + 2])
    A[i] -= k3
    A[i + 1] -= k3
    A[i + 2] -= k3
    cost += (B + 2 * C) * k3

    k2 = min(A[i], A[i + 1])
    A[i] -= k2
    A[i + 1] -= k2
    cost += (B + C) * k2

    cost += B * A[i]
    A[i] = 0

print(cost)
