#!/usr/bin/env python3
"""Generate data/secret for Hardworking Daniel: 9 edge cases x 3 tests + 20 random tests.

Each test gets a .desc file (shown to the jury in DOMjudge). The answers are made by build.py.
"""
import os
import random
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "domjudge", "data", "secret")
MAXN = 999   # n < 10^3
MAXK = 100

rng = random.Random(2026122104)
tests = []


def add(cat, desc, k, s):
    assert 1 <= len(s) <= MAXN and 0 <= k <= MAXK and set(s) <= {"0", "1"}, (cat, len(s), k)
    tests.append((cat, desc, k, s))


def segs(s):
    return 1 + sum(s[i] != s[i - 1] for i in range(1, len(s)))


def build(lengths, first):
    """Segments of the given lengths, alternating, starting with char first."""
    out, ch = [], first
    for length in lengths:
        out.append(ch * length)
        ch = "1" if ch == "0" else "0"
    return "".join(out)


def rand_lengths(nseg, n):
    """Random lengths of nseg segments that add up to n."""
    cuts = sorted(rng.sample(range(1, n), nseg - 1))
    return [b - a for a, b in zip([0] + cuts, cuts + [n])]


def rand_str(n, nseg, first=None):
    return build(rand_lengths(nseg, n), first or rng.choice("01"))


def alt(n, first):
    return build([1] * n, first)


# D1 k = 0: nothing changes
add("k0", "k=0，交錯字串、最長 999", 0, alt(MAXN, "1"))
add("k0", "k=0，隨機字串", 0, rand_str(500, 123))
add("k0", "k=0，0110", 0, "0110")

# D2 all characters the same (n > 1): the answer is 1
add("all-same", "全部是 0、k=0、最長", 0, "0" * MAXN)
add("all-same", "全部是 1、k=100、最長", MAXK, "1" * MAXN)
add("all-same", "11、k=1", 1, "11")

# D3 n = 1
add("n1", "n=1、k=0", 0, "0")
add("n1", "n=1、k=1", 1, "1")
add("n1", "n=1、k=100", MAXK, "0")

# D4 already 2 segments, k >= 1: stays 2, never 1
add("two-segments", "0011、k=1", 1, "0011")
add("two-segments", "1 後面接 998 個 0、k=100", MAXK, "1" + "0" * (MAXN - 1))
add("two-segments", "01、k=5", 5, "01")

# D5 3 segments, k >= 1: s - 2k = 1, but the answer is 2
add("three-segments", "010、k=1", 1, "010")
add("three-segments", "很長的 1 中間夾一個 0、k=3", 3, "1" * 400 + "0" + "1" * (MAXN - 401))
add("three-segments", "0011100、k=2", 2, "0011100")

# D6 k is exactly enough to reach 2 segments
add("k-just-enough", "10 段、k=4，s-2k=2", 4, rand_str(30, 10, "0"))
add("k-just-enough", "11 段、k=5，s-2k=1", 5, rand_str(40, 11, "1"))
add("k-just-enough", "202 段、k=100，最長", MAXK, rand_str(MAXN, 202))

# D7 k far more than needed
add("k-too-many", "交錯字串 n=50、k=100", MAXK, alt(50, "0"))
add("k-too-many", "61 段、k=100", MAXK, rand_str(800, 61))
add("k-too-many", "4 段（001101）、k=100", MAXK, "001101")

# D8 k is not enough: the answer is s - 2k (a solution that removes only 1 per operation fails)
add("k-not-enough", "交錯字串 n=203、k=100，差一次就夠", MAXK, alt(203, "1"))
add("k-not-enough", "101 段、k=10", 10, rand_str(500, 101))
add("k-not-enough", "600 段、k=77，最長", 77, rand_str(MAXN, 600))

# D9 alternating 0101..., maximum length (most segments)
add("alternating", "交錯字串、n=999、從 0 開始、k=1", 1, alt(MAXN, "0"))
add("alternating", "交錯字串、n=999、從 1 開始、k=100", MAXK, alt(MAXN, "1"))
add("alternating", "交錯字串、n=202、k=100，剛好剩 2 段", MAXK, alt(202, "0"))

# random tests
for i in range(20):
    n = rng.randint(500, MAXN) if i < 8 else rng.randint(2, 500)
    if i % 5 == 4:
        n = rng.randint(2, 30)
    nseg = rng.randint(1, n) if i % 2 else rng.randint(1, max(1, n // rng.choice([2, 10, 100])))
    s = rand_str(n, nseg) if nseg > 1 else rng.choice("01") * n
    need = (segs(s) - 1) // 2   # operations needed to reach 2 segments
    if i % 4 == 3:
        k = rng.randint(0, MAXK)
    else:
        k = rng.randint(0, min(MAXK, need + 2))
    add("random", f"隨機：n={n}、{segs(s)} 段、k={k}", k, s)

os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))
seen = {}
for idx, (cat, desc, k, s) in enumerate(tests, 1):
    seen[cat] = seen.get(cat, 0) + 1
    base = os.path.join(OUT, f"{idx:02d}-{cat}-{seen[cat]}")
    with open(base + ".in", "w") as fh:
        fh.write(f"{len(s)} {k}\n{s}\n")
    with open(base + ".desc", "w") as fh:
        fh.write(desc + "\n")
print(f"wrote {len(tests)} tests to {os.path.normpath(OUT)}")
