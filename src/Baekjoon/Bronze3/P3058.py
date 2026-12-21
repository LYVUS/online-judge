def removeOdd(numList):
  for i in range(len(numList)):
    if (numList[i] % 2 == 1): numList[i] = 0

  numList = [num for num in numList if num != 0]
  return numList

testCase = int(input())
for i in range(testCase):
  numList = removeOdd(list(map(int, input().split())))
  print(f"{sum(numList)} {min(numList)}")