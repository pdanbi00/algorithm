import sys
N = int(sys.stdin.readline())
stick = [int(sys.stdin.readline()) for _ in range(N)]
stack = [stick[-1]]
for i in range(N-2, -1, -1):
    if stick[i] > stack[-1]:
        stack.append(stick[i])

print(len(stack))