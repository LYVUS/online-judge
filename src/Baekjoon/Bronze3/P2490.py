for i in range(3):
  inputList = input().split()

  result = 0
  for i in range(4):
    result += int(inputList[i])

  if result == 0:
    print("D")
  elif result == 1:
    print("C")
  elif result == 2:
    print("B")
  elif result == 3:
    print("A")
  else:
    print("E")