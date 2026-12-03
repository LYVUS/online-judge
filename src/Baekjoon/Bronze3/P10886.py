people = int(input())
count = 0

for i in range(people):
  count += int(input())

if count > (people // 2): print("Junhee is cute!")
else: print("Junhee is not cute!")