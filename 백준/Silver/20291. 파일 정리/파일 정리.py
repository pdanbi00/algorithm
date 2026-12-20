N = int(input())
info = dict()
extensions = set()

for _ in range(N):
    arr = input().split('.')
    extensions.add(arr[1])

    if arr[1] in info:
        info[arr[1]] += 1
    else:
        info[arr[1]] = 1

new_extensions = list(extensions)
new_extensions.sort()
for i in range(len(new_extensions)):
    print(new_extensions[i], info[new_extensions[i]])