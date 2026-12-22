import math

treeCount = int(input())

rangeList = []
point = int(input())
for i in range(treeCount - 1):
  inputNum = int(input())
  rangeList.append(inputNum - point)

  point = inputNum

maxRange = math.gcd(*rangeList)

result = 0
for i in range(len(rangeList)):
  result += rangeList[i] // maxRange - 1

print(result)