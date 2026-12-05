def recur(str, left, right, count):
  if left >= right:
    print(f"1 {count}")
  elif str[left] != str[right]:
    print(f"0 {count}")
  else:
    recur(str, left + 1, right - 1, count + 1)

def isPalindrome(str):
  recur(str, 0, len(str) - 1, 1)

testCase = int(input())

for i in range(testCase):
  isPalindrome(input())