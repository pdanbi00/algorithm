word = list(input())
arr = []
N = len(word)
answer = []
for i in range(1, N-1):
    for j in range(i+1, N):
        a = word[:i]
        b = word[i:j]
        c = word[j:]

        a.reverse()
        b.reverse()
        c.reverse()
        arr.append(a + b + c)
for a in arr:
    answer.append(''.join(a))
print(sorted(answer)[0])