import sys

data = sys.stdin.read().split()
n, k, s = int(data[0]), int(data[1]), data[2]
seg = 1 + sum(1 for i in range(1, n) if s[i] != s[i - 1])
print(1 if seg == 1 else max(2, seg - 2 * k))
