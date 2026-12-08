def gcd(a, b):
  while b: a, b = b, a % b

  return a

def lcm(a, b):
  return (a * b) // gcd(a, b)

testCase = int(input())

for i in range(testCase):
  inputList = input().split()

  print(lcm(int(inputList[0]), int(inputList[1])))