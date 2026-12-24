#!/usr/bin/env python3
"""Generate data/secret/*.in for the DOMjudge package (answers are made by build.sh)."""
import os
import random
import sys

MAXN = 99999  # r * c < 10^5

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "domjudge", "data", "secret")

rng = random.Random(20261221)
tests = []


def add(name, r, c, cells):
    assert r >= 1 and c >= 1 and r * c < 10**5 and len(cells) == r * c
    assert all(x in (0, 1, 2) for x in cells)
    tests.append((name, r, c, cells))


def counts(r, c, c1, c2, shuffle=True):
    """r*c cells with exactly c1 ones, c2 twos, the rest zeros."""
    cells = [1] * c1 + [2] * c2 + [0] * (r * c - c1 - c2)
    if shuffle:
        rng.shuffle(cells)
    return cells


def rand_cells(n, p0, p1, p2):
    return rng.choices([0, 1, 2], weights=[p0, p1, p2], k=n)


# small edge cases
add("single-0", 1, 1, [0])
add("single-1", 1, 1, [1])
add("single-2", 1, 1, [2])
add("only-ones-small", 1, 3, [1, 1, 1])                    # 2
add("ones-first-greedy-fails", 1, 5, [1, 1, 1, 2, 2])      # 3
add("ones-first-greedy-fails-2", 2, 3, [2, 1, 1, 1, 0, 2])  # 3
add("one-1-many-2", 4, 5, counts(4, 5, 1, 19))              # 2
add("two-1-many-2", 3, 3, [2, 2, 1, 2, 2, 2, 2, 1, 2])     # 4

# large edge cases
add("all-zero-row", 1, MAXN, [0] * MAXN)                  # 0
add("all-two-column", MAXN, 1, [2] * MAXN)                # 0
add("all-one-square", 316, 316, [1] * (316 * 316))        # 446
add("max-answer", 3, 33333, counts(3, 33333, 316, MAXN - 316))  # 631
add("ones-limited-630", 33333, 3, counts(33333, 3, 315, MAXN - 315))  # 630
add("no-one-full", 99, 1010, counts(99, 1010, 0, 99 * 1010))  # 0

# total height exactly k(k+1)/2, and one less
add("total-tight", 250, 399, counts(250, 399, 1000, 22075))         # 300
add("total-tight-minus-1", 399, 250, counts(399, 250, 1001, 22074))  # 299
# number of 1s exactly ceil(k/2)
add("ones-tight", 300, 333, counts(300, 333, 150, 50000))           # 300
add("ones-tight-minus-1", 333, 300, counts(333, 300, 149, 50000))   # 298

# ones-first greedy fails at a larger scale: few 2s, the 1s are just enough
add("ones-first-large", 200, 300, counts(200, 300, 2000, 300))     # twos-first is needed

# random, different shapes and mixes
shapes = [(1, MAXN), (MAXN, 1), (316, 316), (123, 813), (999, 100), (7, 14285)]
mixes = [(1, 1, 1), (5, 1, 1), (1, 5, 1), (1, 1, 5), (10, 0, 1), (1, 1, 30)]
for i, ((r, c), (p0, p1, p2)) in enumerate(zip(shapes, mixes), 1):
    add(f"random-{i}", r, c, rand_cells(r * c, p0, p1, p2))
for i in range(1, 5):
    r = rng.randint(1, 300)
    c = rng.randint(1, MAXN // r)
    add(f"random-small-{i}", r, c, rand_cells(r * c, rng.random(), rng.random(), rng.random()))

os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith((".in", ".ans")):
        os.remove(os.path.join(OUT, f))
for idx, (name, r, c, cells) in enumerate(tests, 1):
    path = os.path.join(OUT, f"{idx:02d}-{name}.in")
    with open(path, "w") as fh:
        fh.write(f"{r} {c}\n")
        for i in range(r):
            fh.write(" ".join(map(str, cells[i * c:(i + 1) * c])) + "\n")
print(f"wrote {len(tests)} tests to {os.path.normpath(OUT)}")
