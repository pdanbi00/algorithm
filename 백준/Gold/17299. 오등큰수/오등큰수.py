N = int(input())
nums = list(map(int, input().split()))

count = [0] * 1000001
stack = []
res = [-1] * N

for num in nums:
    count[num] += 1

for i in range(N):
    while stack and count[nums[stack[-1]]] < count[nums[i]]:
        res[stack.pop()] = nums[i]

    stack.append(i)

print(" ".join(map(str, res)))