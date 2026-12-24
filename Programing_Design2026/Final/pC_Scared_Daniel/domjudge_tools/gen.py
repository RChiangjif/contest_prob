#!/usr/bin/env python3
"""Generate data/secret for Scared Daniel: 12 edge cases x 3 tests + 11 random tests.

Each test gets a .desc file (shown to the jury in DOMjudge). The answers are made by build.py.
"""
import os
import random
import sys

import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "domjudge", "data", "secret")
MAXV = 10**9

rng = random.Random(2026122103)
tests = []

# Background and ghost alphabets are disjoint, so blocks that were not planted never match.
BG = list(range(0, 10))
GH = list(range(10, 20))
# Different values that look equal if stored in char/short (same low 8/16 bits) or float.
BIG = [1000000000, 1000000000 - 65536, 1000000000 - 256, 999999990]


def add(cat, desc, t, a, g):
    n, m, r, c = len(a), len(a[0]), len(g), len(g[0])
    assert 1 <= r <= n <= 100 and 1 <= c <= m <= 100 and 0 <= t <= r * c, (cat, n, m, r, c, t)
    assert all(len(row) == m for row in a) and all(len(row) == c for row in g)
    assert all(0 <= x <= MAXV for row in a + g for x in row)
    tests.append((cat, desc, t, a, g))


def mat(n, m, vals):
    return [[rng.choice(vals) for _ in range(m)] for _ in range(n)]


def const(n, m, v):
    return [[v] * m for _ in range(n)]


def other(v, pool=None):
    """A value different from v."""
    if pool:
        return rng.choice([x for x in pool if x != v])
    return v + 1 if v < MAXV else v - 1


def plant(a, g, i, j, mism=0, pool=None, collide=False):
    """Copy g into a at (i, j), then make exactly mism of its cells differ from g.

    With collide=True a changed cell differs by exactly 65536 (same low 16 bits)."""
    r, c = len(g), len(g[0])
    bad = set(rng.sample([(x, y) for x in range(r) for y in range(c)], mism))
    for x in range(r):
        for y in range(c):
            v = g[x][y]
            if (x, y) in bad:
                v = (v - 65536 if v >= 65536 else v + 65536) if collide else other(v, pool)
            a[i + x][j + y] = v


def sub(a, i, j, r, c):
    return [row[j:j + c] for row in a[i:i + r]]


# E1 smallest input
add("min-1x1", "最小輸入 1x1，相同、t=0", 0, [[5]], [[5]])
add("min-1x1", "最小輸入 1x1，不同、t=0", 0, [[0]], [[MAXV]])
add("min-1x1", "最小輸入 1x1，不同、t=1", 1, [[3]], [[4]])

# E2 ghost as large as the whole picture: only one block
a = mat(5, 7, [0, 1, 2]); g = [row[:] for row in a]; plant(g, a, 0, 0, 4, [0, 1, 2])
add("whole", "鬼臉跟畫面一樣大，剛好 t 格不同", 4, a, g)
a = mat(100, 100, BG); g = [row[:] for row in a]; plant(g, a, 0, 0, 38, BG)
add("whole", "鬼臉跟畫面一樣大（100x100），t+1 格不同", 37, a, g)
a = mat(100, 100, range(MAXV + 1)); g = [row[:] for row in a]
add("whole", "鬼臉跟畫面一樣大（100x100），完全一樣、t=0", 0, a, g)

# E3 ghost of size 1x1: every cell is a block
add("ghost-1x1", "鬼臉 1x1，100x100 的 0/1，t=0", 0, mat(100, 100, [0, 1]), [[1]])
add("ghost-1x1", "鬼臉 1x1，t=1，每格都算（答案 10000）", 1,
    mat(100, 100, range(MAXV + 1)), [[rng.randint(0, MAXV)]])
add("ghost-1x1", "鬼臉 1x1，37x81，t=0", 0, mat(37, 81, range(10)), [[7]])

# E4 t = 0 with many overlapping exact matches
pat = rng.sample(range(100, 200), 6)
a = [[pat[(i % 2) * 3 + j % 3] for j in range(100)] for i in range(100)]
add("t0-overlap", "t=0，週期性圖案，很多重疊的完全相符", 0, a, sub(a, 0, 0, 4, 6))
add("t0-overlap", "t=0，全部是 7，每個位置都相符", 0, const(100, 100, 7), const(10, 10, 7))
a = mat(50, 80, [0, 1])
add("t0-overlap", "t=0，隨機 0/1，鬼臉取自畫面中的一塊", 0, a, sub(a, 17, 33, 3, 4))

# E5 t = r*c: every block counts
add("t-max", "t=r*c，每格都不同但每個位置都算", 30 * 40, const(100, 100, 0), const(30, 40, MAXV))
add("t-max", "t=r*c，13x57、鬼臉 13x1", 13, mat(13, 57, BG), mat(13, 1, GH))
add("t-max", "t=r*c，100x100、鬼臉 50x50", 2500, mat(100, 100, [0, 1]), mat(50, 50, [0, 1]))

# E6 blocks with exactly t mismatches (<= vs <)
a = mat(60, 60, BG); g = mat(5, 5, GH)
for idx, mism in enumerate([3, 3, 3, 3, 3, 4, 4, 4, 2, 0, 3, 4]):
    plant(a, g, 10 * (idx // 4) + 2, 10 * (idx % 4) + 3, mism, GH)
add("t-exact", "有很多 block 剛好 t 個不同，也有 t+1 個不同", 3, a, g)
a = const(40, 50, 0)
for _ in range(25):
    a[rng.randrange(40)][rng.randrange(50)] = 1
add("t-exact", "t=r*c-1，只有完全不同的 block 不算", 11, a, const(3, 4, 1))
a = mat(20, 100, BG); g = mat(2, 6, GH)
for idx, mism in enumerate([2, 2, 3, 1, 2, 3, 2]):
    plant(a, g, 3 * (idx % 3) + 1 + (idx % 2) * 10, 13 * idx + 2, mism, GH)
add("t-exact", "2x6 鬼臉，t=2，剛好 2 個和 3 個不同的混在一起", 2, a, g)

# E7 the ghost appears only in the last row / last column of positions
a = mat(50, 60, BG); g = mat(4, 5, GH); plant(a, g, 46, 55)
add("last-position", "唯一的鬼在右下角", 0, a, g)
a = mat(40, 70, BG); g = mat(3, 6, GH)
for j, mism in [(5, 0), (20, 1), (33, 1), (64, 0)]:
    plant(a, g, 37, j, mism, GH)
add("last-position", "鬼都在最後一列位置（含右下角）", 1, a, g)
a = mat(70, 40, BG); g = mat(6, 3, GH)
for i, mism in [(3, 2), (20, 1), (50, 0)]:
    plant(a, g, i, 37, mism, GH)
add("last-position", "鬼都在最後一行位置", 2, a, g)

# E8 a single row or a single column
add("one-line", "畫面只有一列（1x100），鬼臉 1x5", 1, mat(1, 100, [0, 1, 2]), mat(1, 5, [0, 1, 2]))
a = mat(100, 1, [0, 1])
add("one-line", "畫面只有一行（100x1），鬼臉 7x1", 0, a, sub(a, 40, 0, 7, 1))
add("one-line", "畫面只有一列（1x73），鬼臉 1x1", 0, mat(1, 73, [0, 1, 2, 3]), [[2]])

# E9 only one row (r = n) or one column (c = m) of block positions
a = mat(20, 100, [0, 1]); g = mat(20, 13, [0, 1])
for j, mism in [(0, 0), (30, 5), (60, 6), (87, 3)]:
    plant(a, g, 0, j, mism, [0, 1])
add("one-line-of-blocks", "r=n，只有一排位置可以放鬼臉", 5, a, g)
a = mat(100, 20, [0, 1, 2]); g = mat(9, 20, [0, 1, 2])
for i, mism in [(0, 10), (40, 11), (91, 2)]:
    plant(a, g, i, 0, mism, [0, 1, 2])
add("one-line-of-blocks", "c=m，只有一行位置可以放鬼臉", 10, a, g)
a = mat(100, 100, [0, 1]); g = sub(a, 0, 1, 100, 99); plant(g, sub(a, 0, 1, 100, 99), 0, 0, 50, [0, 1])
add("one-line-of-blocks", "r=n 且 c=m-1，只有兩個位置", 50, a, g)

# E10 n != m and r != c (catches swapped rows and columns)
for n, m, r, c, t in [(30, 100, 2, 17, 4), (100, 30, 17, 2, 4), (45, 77, 9, 4, 6)]:
    a = mat(n, m, [0, 1]); g = mat(r, c, [0, 1])
    for _ in range(6):
        plant(a, g, rng.randint(0, n - r), rng.randint(0, m - c), rng.randint(0, t + 2), [0, 1])
    add("non-square", f"非正方形：{n}x{m}、鬼臉 {r}x{c}", t, a, g)

# E11 large values that collide in char / short / float
a = mat(60, 60, BIG + [0]); g = mat(4, 4, BIG)
for idx in range(8):
    plant(a, g, 7 * idx + 1, 7 * idx + 1, idx % 2, BIG, collide=(idx % 4 == 1))
add("big-values", "大數值，t=0，不同的格子只差在高位或 float 精度", 0, a, g)
add("big-values", "大數值，鬼臉 1x1 = 10^9，t=0", 0, mat(100, 100, BIG + [0]), [[MAXV]])
a = mat(30, 90, BIG); g = mat(3, 7, BIG)
for idx, mism in enumerate([0, 1, 2, 3, 3, 4, 3, 2, 4, 3]):
    plant(a, g, 3 * (idx % 9), 8 * idx + 1, mism, collide=True)
add("big-values", "大數值，3x7 鬼臉，t=2，不同的格子只差 65536", 2, a, g)

# E12 maximum amount of work (about 6.5 million comparisons, no early stop)
add("max-work", "100x100、鬼臉 50x50，全部相同、t=0", 0, const(100, 100, 7), const(50, 50, 7))
add("max-work", "100x100、鬼臉 51x50，隨機 0/1，t 約一半", 1275, mat(100, 100, [0, 1]), mat(51, 50, [0, 1]))
add("max-work", "100x100、鬼臉 50x51，隨機 0/1，t 約一半", 1260, mat(100, 100, [0, 1]), mat(50, 51, [0, 1]))

# random tests: t is picked from the mismatch counts, so the answer is neither 0 nor everything
def mismatch_counts(a, g):
    a, g = np.array(a), np.array(g)
    (n, m), (r, c) = a.shape, g.shape
    cnt = np.zeros((n - r + 1, m - c + 1), dtype=np.int64)
    for x in range(r):
        for y in range(c):
            cnt += a[x:x + n - r + 1, y:y + m - c + 1] != g[x, y]
    return cnt


alphabets = [[0, 1], [0, 1, 2], list(range(10)), BIG, list(range(MAXV - 3, MAXV + 1))]
for i in range(11):
    if i < 5:
        n, m = rng.randint(80, 100), rng.randint(80, 100)
    else:
        n, m = rng.randint(1, 100), rng.randint(1, 100)
    r = rng.randint(1, max(1, n // rng.choice([1, 2, 4, 8])))
    c = rng.randint(1, max(1, m // rng.choice([1, 2, 4, 8])))
    vals = rng.choice(alphabets[:3]) if i % 3 else rng.choice(alphabets)
    a, g = mat(n, m, vals), mat(r, c, vals)
    for _ in range(rng.randint(0, 8)):
        plant(a, g, rng.randint(0, n - r), rng.randint(0, m - c), rng.randint(0, r * c // 3), vals)
    cnt = np.sort(mismatch_counts(a, g), axis=None)
    t = int(cnt[int(rng.uniform(0, 0.6) * (len(cnt) - 1))])
    add("random", f"隨機：{n}x{m}、鬼臉 {r}x{c}、t={t}", t, a, g)

os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))
seen = {}
for idx, (cat, desc, t, a, g) in enumerate(tests, 1):
    seen[cat] = seen.get(cat, 0) + 1
    base = os.path.join(OUT, f"{idx:02d}-{cat}-{seen[cat]}")
    with open(base + ".in", "w") as fh:
        fh.write(f"{len(a)} {len(a[0])} {len(g)} {len(g[0])} {t}\n")
        for row in a + g:
            fh.write(" ".join(map(str, row)) + "\n")
    with open(base + ".desc", "w") as fh:
        fh.write(desc + "\n")
print(f"wrote {len(tests)} tests to {os.path.normpath(OUT)}")
