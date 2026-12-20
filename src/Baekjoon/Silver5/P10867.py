numCount = int(input())
numList = list(set(map(int, input().split())))

numList.sort()
print(" ".join(map(str, numList)))