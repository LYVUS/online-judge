minimun = 101
sum = 0

for i in range(7):
  num = int(input())
  if num % 2 == 0: continue

  sum += num
  if minimun > num: minimun = num

if sum == 0: print(-1)
else: print(f"{sum}\n{minimun}")