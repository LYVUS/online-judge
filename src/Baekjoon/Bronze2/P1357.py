def rev(num: int):
  while not (num % 10): num = num // 10

  numStr = str(num)[::-1]
  return int(numStr)

numA, numB = map(int, input().split())
print(rev(rev(numA) + rev(numB)))