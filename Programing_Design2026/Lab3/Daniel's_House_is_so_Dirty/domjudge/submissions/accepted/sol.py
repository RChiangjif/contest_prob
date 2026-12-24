import sys

data = sys.stdin.buffer.read().split()
r, c = int(data[0]), int(data[1])
cells = data[2:2 + r * c]
one = cells.count(b"1")
two = cells.count(b"2")

k = 0
while (k + 2) // 2 <= one and (k + 1) * (k + 2) // 2 <= one + 2 * two:
    k += 1
print(k)
