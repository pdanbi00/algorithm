time = input().split(":")

cnt = 0

for i in range(3):
    for j in range(3):
        for k in range(3):
            if i != j and j != k and k != i:
                # print(i, j, k)
                if 1 <= int(time[i]) <= 12:
                    if 0 <= int(time[j]) <= 59 and 0 <= int(time[k]) <= 59:
                        cnt += 1

print(cnt)