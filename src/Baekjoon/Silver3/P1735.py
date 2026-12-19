import math

a, b = map(int, input().split())
c, d = map(int, input().split())

son = (a * d) + (b * c)
mom = b * d

gcd = math.gcd(son, mom)
son = son // gcd
mom = mom // gcd

print(f"{son} {mom}")