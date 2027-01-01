line = input()

ans = ''
for i in range(len(line)):
    tmp = ord(line[i]) - 3
    if tmp < 65:
        tmp = ord(line[i]) - 3 + 26

    ans += chr(tmp)

print(ans)