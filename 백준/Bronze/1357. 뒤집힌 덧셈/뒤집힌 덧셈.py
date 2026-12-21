X, Y = input().split()
newX = int(X[::-1])
newY = int(Y[::-1])
Rev = list(str(newX+newY))[::-1]
print(int(''.join(Rev)))