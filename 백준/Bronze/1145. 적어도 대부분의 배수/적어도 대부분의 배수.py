nums = list(map(int, input().split()))

target = min(nums)

while True:
    cnt = 0
    for i in range(5):
        if target % nums[i] == 0:
            cnt += 1
    if cnt >= 3:
        print(target)
        break

    target += 1