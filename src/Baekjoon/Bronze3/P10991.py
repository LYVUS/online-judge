num = int(input())

for i in range(num):
  star = " ".join(["*"] * (i + 1))

  print((" " * (num - i - 1)) + star)