inputList = input().split()

defence = int(inputList[0])
pierce = (defence * int(inputList[1]) / 100)

if (defence - pierce >= 100): print(0)
else: print(1)