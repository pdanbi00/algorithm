line = input()
answer = 0

for i in range(len(line)):
    if line[i] in ['a', 'e', 'i', 'o', 'u']:
        answer += 1
        
print(answer)