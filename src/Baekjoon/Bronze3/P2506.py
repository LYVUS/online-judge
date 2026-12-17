qNum = int(input())
ansList = list(map(int, input().split()))
result = 0

count = 0
for i in range(qNum):
  if ansList[i] == 0:
    count = 0
  else:
    count += 1
    result += count

print(result)