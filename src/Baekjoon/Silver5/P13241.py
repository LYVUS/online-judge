def gcd(a, b):
  while b: a, b = b, a % b
  return a

def lcm(a, b):
  return a * b // gcd(a, b)

inputNum = input().split()
print(lcm(int(inputNum[0]), int(inputNum[1])))