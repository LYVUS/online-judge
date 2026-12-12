def calc(str):
  numList = list(str)
  result = 1 + len(numList)

  for i in range(len(numList)):
    if numList[i] == "0": result += 4
    elif numList[i] == "1": result += 2
    else: result += 3

  return result

while True:
  str = input()
  if (str == "0"): break

  print(calc(str))