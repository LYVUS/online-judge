people = 0
max = 0

for i in range(4):
  inputList = input().split()

  people += (int(inputList[1]) - int(inputList[0]))
  if people > max: max = people

if (max > 10000): max = 10000
print(max)
