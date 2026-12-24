while True:
    line = input()
    if line == "END":
        break

    tmp = line[::-1]
    print(''.join(tmp))